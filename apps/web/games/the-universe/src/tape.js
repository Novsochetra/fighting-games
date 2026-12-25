import { RIBBON } from './art/ribbon.js';

const TONES = {
  life: RIBBON.life,
  plant: RIBBON.life,
  air: RIBBON.life,
  animal: RIBBON.creature,
  hit: RIBBON.blow,
  fire: RIBBON.blow,
  end: RIBBON.blow,
  ice: RIBBON.cold,
  sea: RIBBON.cold,
  you: RIBBON.you,
};
const SLANT = 0.25;

function titleFont(element) {
  const tokens = getComputedStyle(element);

  return `${tokens.getPropertyValue('--font-size-cap')} ${tokens.getPropertyValue('--font-plate')}`;
}

const STEPS = [1, 2, 5, 10, 20, 50, 100, 200, 500];
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

export function shortTime(t) {
  const f = (v, u) => `${v % 1 === 0 ? v.toFixed(0) : +v.toFixed(2)} ${u}`;

  return t >= 1e6 ? f(t / 1e6, 'trillion') : t >= 1000 ? f(t / 1000, 'billion') : f(t, 'million');
}

export class Tape {
  constructor(box, tip, hooks) {
    this.box = box;
    this.tip = tip;
    this.hooks = hooks;
    this.span = 5200;
    this.wantSpan = 5200;
    this.shown = 0;
    this.held = false;
    this.sent = 0;
    this.c = document.createElement('canvas');
    box.append(this.c);
    this.x = this.c.getContext('2d');
    this.font = titleFont(box);
    new ResizeObserver(() => this.fit()).observe(box);
    this.fit();
    this.listen();
  }

  fit() {
    const r = this.box.getBoundingClientRect(),
      d = Math.min(devicePixelRatio || 1, 2);
    this.w = Math.max(40, r.width);
    this.h = Math.max(20, r.height);
    this.c.width = this.w * d;
    this.c.height = this.h * d;
    this.x.setTransform(d, 0, 0, d, 0, 0);
  }

  at(px) {
    return this.shown + ((px - this.w / 2) / this.w) * this.span;
  }

  px(t) {
    return this.w / 2 + ((t - this.shown) / this.span) * this.w;
  }

  zoom(k) {
    this.wantSpan = clamp(this.wantSpan * k, 60, 4e6);
  }

  near(px) {
    const s = this.hooks.state();
    let best = null,
      bd = 8;
    for (const m of s.marks) {
      const d = Math.abs(this.px(m.t) - px);
      if (d < bd) {
        bd = d;
        best = m;
      }
    }

    return best;
  }

  listen() {
    const b = this.box,
      pts = new Map();
    let moved = 0,
      from = 0,
      start = 0,
      pinch = 0;
    const local = (e) => e.clientX - b.getBoundingClientRect().left;
    b.addEventListener('pointerdown', (e) => {
      b.setPointerCapture(e.pointerId);
      pts.set(e.pointerId, e.clientX);
      moved = 0;
      from = e.clientX;
      start = this.shown;
      this.tip.hidden = true;
    });
    b.addEventListener('pointermove', (e) => {
      if (!pts.has(e.pointerId)) {
        const m = e.pointerType === 'mouse' && this.near(local(e));
        this.tip.hidden = !m;
        if (m) {
          this.tip.textContent = m.text;
          const r = b.getBoundingClientRect();
          this.tip.style.left = `${clamp(r.left + this.px(m.t), 120, innerWidth - 120)}px`;
          this.tip.style.bottom = `${innerHeight - r.top + 8}px`;
        }

        b.style.cursor = m ? 'pointer' : 'grab';
        return;
      }

      pts.set(e.pointerId, e.clientX);
      if (pts.size === 2) {
        const [p, q] = [...pts.values()],
          d = Math.abs(p - q);
        if (pinch) {
          this.zoom(pinch / Math.max(8, d));
        }

        pinch = d;
        moved = 99;
        from = e.clientX;
        start = this.shown;
        return;
      }

      moved = Math.max(moved, Math.abs(e.clientX - from));
      if (moved < 5) {
        return;
      }

      this.held = true;
      b.style.cursor = 'grabbing';
      const s = this.hooks.state();
      this.shown = Math.max(s.first, start - ((e.clientX - from) / this.w) * this.span);
      this.hooks.drag(this.shown);
    });
    const up = (e) => {
      if (!pts.delete(e.pointerId)) {
        return;
      }

      if (pts.size < 2) {
        pinch = 0;
      }

      if (pts.size) {
        return;
      }

      b.style.cursor = 'grab';
      if (this.held) {
        this.held = false;
        this.hooks.go(this.shown);
        return;
      }

      if (moved > 5 || e.type === 'pointercancel') {
        return;
      }

      const m = this.near(local(e));
      this.hooks.go(m ? m.t + (m.kind === 'you' ? 0 : 1) : this.at(local(e)));
    };
    b.addEventListener('pointerup', up);
    b.addEventListener('pointercancel', up);
    b.addEventListener('pointerleave', () => {
      this.tip.hidden = true;
    });
    b.addEventListener(
      'wheel',
      (e) => {
        e.preventDefault();
        if (Math.abs(e.deltaX) > Math.abs(e.deltaY) || e.shiftKey) {
          const d = ((e.shiftKey ? e.deltaY : e.deltaX) / this.w) * this.span,
            s = this.hooks.state();
          this.shown = Math.max(s.first, this.shown + d);
          this.held = true;
          this.hooks.drag(this.shown);
          clearTimeout(this.rest);
          this.rest = setTimeout(() => {
            this.held = false;
            this.hooks.go(this.shown);
          }, 220);
        } else {
          this.zoom(Math.exp(clamp(e.deltaY, -120, 120) * 0.004));
        }
      },
      { passive: false },
    );
    b.addEventListener('keydown', (e) => {
      const k = { ArrowLeft: -1, ArrowRight: 1, PageDown: -10, PageUp: 10 }[e.code];
      if (k) {
        e.preventDefault();
        e.stopPropagation();
        this.hooks.go(this.hooks.state().now + (k * this.span) / 60);
      } else if (e.code === 'Home') {
        e.preventDefault();
        this.hooks.go(0);
      } else if (e.key === '+' || e.key === '=') {
        this.zoom(0.7);
      } else if (e.key === '-') {
        this.zoom(1.4);
      }
    });
  }

  slab({ at, bottom, tall, wide, tone }) {
    const pen = this.x,
      lean = tall * SLANT;
    pen.fillStyle = tone;
    pen.beginPath();
    pen.moveTo(at - wide / 2, bottom);
    pen.lineTo(at + wide / 2, bottom);
    pen.lineTo(at + wide / 2 + lean, bottom - tall);
    pen.lineTo(at - wide / 2 + lean, bottom - tall);
    pen.fill();
  }

  draw(dt) {
    const s = this.hooks.state(),
      { x, w, h } = this;
    this.span *= Math.pow(this.wantSpan / this.span, clamp(dt * 9, 0, 1));
    if (!this.held) {
      const gap = s.now - this.shown;
      this.shown = Math.abs(gap) > this.span * 40 ? s.now : this.shown + gap * clamp(dt * 10, 0, 1);
    }

    x.clearRect(0, 0, w, h);
    const y = h * 0.6,
      zero = this.px(-s.off),
      first = this.px(s.first);
    const known = clamp(this.px(s.known), 0, w),
      glow = x.createLinearGradient(0, 0, w, 0);
    RIBBON.bed.forEach((tone, i) => glow.addColorStop(i / 2, tone));
    x.fillStyle = glow;
    x.fillRect(Math.max(0, zero), y - 13, w - Math.max(0, zero), 17);
    const a = Math.max(0, this.px(s.starBorn)),
      dies = s.starDies == null ? w + 10 : this.px(s.starDies);
    if (dies > a) {
      x.fillStyle = 'rgba(255,214,140,.30)';
      x.fillRect(a, y + 1, clamp(dies, 0, w) - a, 3);
      if (s.starDies != null) {
        const red = this.px(s.starDies - (s.starDies - s.starBorn) * 0.035);
        x.fillStyle = 'rgba(255,90,50,.85)';
        x.fillRect(Math.max(a, red), y + 1, clamp(dies, 0, w) - Math.max(a, red), 3);
      }
    }

    if (s.starDies != null && dies < w) {
      x.fillStyle = 'rgba(159,220,234,.30)';
      x.fillRect(Math.max(0, dies), y + 1, w - Math.max(0, dies), 3);
    }

    x.strokeStyle = RIBBON.known;
    x.lineWidth = 1.5;
    x.beginPath();
    x.moveTo(Math.max(0, zero), y + 0.5);
    x.lineTo(Math.max(known, zero), y + 0.5);
    x.stroke();
    x.setLineDash([3, 6]);
    x.strokeStyle = RIBBON.unknown;
    x.beginPath();
    x.moveTo(Math.max(known, zero), y + 0.5);
    x.lineTo(w, y + 0.5);
    x.stroke();
    x.setLineDash([]);
    const raw = (this.span / w) * 112,
      p10 = 10 ** Math.floor(Math.log10(raw)),
      step = STEPS.map((q) => q * p10).find((q) => q >= raw) || p10 * 10,
      lo = this.at(-60) + s.off,
      hi = this.at(w + 60) + s.off;
    x.font = this.font;
    x.textAlign = 'center';
    x.textBaseline = 'alphabetic';
    for (let t = Math.max(0, Math.ceil(lo / step) * step); t <= hi; t += step) {
      const q = this.px(t - s.off);
      x.fillStyle = RIBBON.tick;
      x.fillRect(q, y - 5, 1.5, 11);
      const edge = clamp(Math.min(q, w - q) / 46, 0, 1),
        mid = clamp((Math.abs(q - w / 2) - 6) / 10, 0.25, 1);
      if (t > 0) {
        x.fillStyle = `rgba(214,206,200,${0.92 * edge * mid})`;
        x.fillText(shortTime(t), q, h - 3);
      }
    }

    for (let t = (Math.ceil((lo / step) * 10) * step) / 10; t <= hi; t += step / 10) {
      if (t > 0) {
        x.fillStyle = RIBBON.smallTick;
        x.fillRect(this.px(t - s.off), y - 3, 1, 7);
      }
    }

    if (zero > 0) {
      x.fillStyle = 'rgba(0,0,0,.55)';
      x.fillRect(0, 0, zero, h);
      const g = x.createLinearGradient(zero - 3, 0, zero + 46, 0);
      g.addColorStop(0, 'rgba(255,236,210,.95)');
      g.addColorStop(0.12, 'rgba(255,160,100,.5)');
      g.addColorStop(1, 'rgba(255,125,85,0)');
      x.fillStyle = g;
      x.fillRect(zero - 1, 2, 47, h - 4);
      if (zero > 74) {
        x.textAlign = 'right';
        x.fillStyle = 'rgba(214,206,200,.85)';
        x.fillText('Big bang', zero - 9, y + 2);
      }
    }

    for (const m of s.marks) {
      const q = this.px(m.t);
      if (q < -3 || q > w + 3) {
        continue;
      }

      const tall = m.kind === 'you' ? 20 : 14;
      this.slab({ at: q, bottom: y - 6, tall, wide: 4, tone: TONES[m.kind] || RIBBON.other });
    }

    x.shadowColor = RIBBON.cursorGlow;
    x.shadowBlur = 10;
    x.fillStyle = RIBBON.cursor;
    x.fillRect(w / 2 - 1, 6, 2, y + 4);
    this.slab({ at: w / 2, bottom: 9, tall: 9, wide: 14, tone: RIBBON.cursor });
    x.shadowBlur = 0;
    for (const [from, to] of [
      [0, 40],
      [w, w - 40],
    ]) {
      const g = x.createLinearGradient(from, 0, to, 0);
      g.addColorStop(0, 'rgba(0,0,0,1)');
      g.addColorStop(1, 'rgba(0,0,0,0)');
      x.globalCompositeOperation = 'destination-out';
      x.fillStyle = g;
      x.fillRect(Math.min(from, to), 0, 40, h);
      x.globalCompositeOperation = 'source-over';
    }

    this.box.setAttribute('aria-valuetext', `${shortTime(Math.round(s.now + s.off))} years`);
    void first;
  }
}

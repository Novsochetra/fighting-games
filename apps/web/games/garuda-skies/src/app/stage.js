import { createRenderer } from '../engine/renderer.js';
import { lensOf } from '../engine/view.js';
import { dot } from '../lib/vectors.js';
import { createPixels } from '../ui/pixels.js';
import { cardPixelFor, isPhoneSized, worldPixelFor } from './pixel-size.js';

const COARSEST_HEIGHT = 180;
const MARGIN = 14;

// Two canvases share the window. The world may drop to bigger dots when frames get slow; the cards
// and the dials never do.
export class Stage {
  constructor({ window, worldCanvas, cardCanvas, safeArea }) {
    Object.assign(this, { window, worldCanvas, cardCanvas, safeArea });
    this.renderer = createRenderer(worldCanvas);
    this.pixels = createPixels(cardCanvas);
    this.extra = 0;
    this.resize();
  }

  resize() {
    const { window } = this;
    this.ratio = window.devicePixelRatio || 1;
    this.wide = Math.max(1, Math.round(window.innerWidth * this.ratio));
    this.tall = Math.max(1, Math.round(window.innerHeight * this.ratio));
    this.worldDot = worldPixelFor(this) + this.extra;
    this.cardDot = cardPixelFor(this, isPhoneSized(window));
    this.renderer.resize(...this.fit(this.worldCanvas, this.worldDot));
    this.pixels.resize(...this.fit(this.cardCanvas, this.cardDot));
  }

  fit(canvas, dotSize) {
    const width = Math.ceil(this.wide / dotSize);
    const height = Math.ceil(this.tall / dotSize);
    canvas.style.width = `${(width * dotSize) / this.ratio}px`;
    canvas.style.height = `${(height * dotSize) / this.ratio}px`;

    return [width, height];
  }

  setExtra(extra) {
    this.extra = extra;
    this.resize();
  }

  canCoarsen() {
    return this.tall / (this.worldDot + 1) >= COARSEST_HEIGHT;
  }

  isPortrait() {
    return this.tall > this.wide;
  }

  lensFor({ view, shift }) {
    return lensOf({ tall: Math.tan(view / 2), shift }, this.worldCanvas);
  }

  toCard({ clientX, clientY }) {
    return {
      x: (clientX * this.ratio) / this.cardDot,
      y: (clientY * this.ratio) / this.cardDot,
    };
  }

  project(offset, axes, lens) {
    const deep = dot(offset, axes[2]);
    if (deep < 0.5) {
      return null;
    }

    const x = dot(offset, axes[0]) / (deep * lens[0]);
    const y = dot(offset, axes[1]) / (deep * lens[1]) - lens[2];
    const scale = this.worldDot / this.cardDot / 2;

    return [(1 + x) * this.worldCanvas.width * scale, (1 - y) * this.worldCanvas.height * scale];
  }

  area() {
    const safe = this.safeArea();
    const toDots = (length) => Math.ceil((length * this.ratio) / this.cardDot);
    const left = MARGIN + toDots(safe.left);
    const top = MARGIN - 2 + toDots(safe.top);
    const right = Math.floor(this.wide / this.cardDot) - MARGIN - toDots(safe.right);
    const bottom = Math.floor(this.tall / this.cardDot) - MARGIN + 2 - toDots(safe.bottom);

    return {
      left,
      top,
      right,
      bottom,
      width: right - left,
      height: bottom - top,
      middle: Math.round((left + right) / 2),
      isPhone: isPhoneSized(this.window),
    };
  }
}

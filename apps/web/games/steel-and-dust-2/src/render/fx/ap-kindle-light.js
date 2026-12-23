import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_KINDLE } from '../../data/ap.js';
import { ringSize } from '../../sim/bosses/ap-times.js';
import { PIXEL, fillRows, fineRect, flicker, inLight } from './fine-pixels.js';
import { drawGhostLight, drawHalo, drawPainted, drawRing, rowsOf } from './ghost-glow.js';

const FLAT = 0.2;
const RINGS = [104, 84, 62];
const SPARKS = 12;
const RAYS = { count: 13, apart: 4, alpha: 0.6 };
// so far out a ray goes by her face, and so faint it may lie over her hair
const BY_HER = { off: 14, alpha: 0.3 };

function paintedRing(time) {
  const wide = ringSize(time) * 2;
  const frame = RINGS.findIndex((size) => size <= wide + 6);

  return `ap-ring-${frame < 0 ? RINGS.length - 1 : frame}`;
}

function drawRisingSparks(context, { x, y, time }, size) {
  inLight(context, () => {
    for (let i = 0; i < SPARKS; i++) {
      const rise = (time * 0.7 + i * 11) % 34;
      context.globalAlpha = 0.9 * (1 - rise / 34);
      context.fillStyle = AP_COLORS.pale;
      const across = Math.cos(i * 2.4 + time * 0.06) * size * 0.9;
      fineRect(context, { x: x + across, y: y - rise, width: 1, height: PIXEL * 3 });
    }
  });
  context.globalAlpha = 1;
}

// the ring of light closes on the spot she will kindle at, over the fainter one it will close to
export function drawKindleRing(painter, { x, y, time }, { fx }) {
  const { context } = painter;
  const { to, closes } = AP_KINDLE;
  context.globalAlpha = 0.3 + 0.3 * (time / closes);
  context.fillStyle = AP_COLORS.under;
  fillRows(context, { x, y, rows: rowsOf(to, to * FLAT) });
  context.globalAlpha = 1;

  drawHalo(painter, { x, y, wide: to * 1.4, tall: to * 0.4, alpha: 0.4 + 0.6 * (time / closes) });
  drawPainted(painter, fx, paintedRing(time), { x, y });

  const size = ringSize(time);
  const isShut = time > closes - 14 && (time >> 1) & 1;
  const color = isShut ? AP_COLORS.white : AP_COLORS.pale;
  const ring = { x, y, wide: size, tall: size * FLAT };
  drawRing(context, { ...ring, wide: size + 1, width: 5, color: AP_COLORS.under, alpha: 0.7 });
  drawRing(context, { ...ring, width: 3, color });
  drawRisingSparks(context, { x, y, time }, size);
}

const leftOf = ({ time }) => 1 - time / AP_KINDLE.life;

function drawRays(context, shot, { from = 0, alpha }) {
  const left = leftOf(shot);
  inLight(context, () => {
    context.globalAlpha = alpha * left;
    for (let i = 0; i < RAYS.count; i++) {
      const off = (i - (RAYS.count - 1) / 2) * RAYS.apart;
      if (Math.abs(off) >= from) {
        const tall = AP_KINDLE.tall * left * (0.4 + 0.6 * flicker(i, shot.time >> 1));
        context.fillStyle = i % 2 ? AP_COLORS.pale : AP_COLORS.jade;
        fineRect(context, { x: shot.x + off, y: shot.y - tall, width: 1, height: tall });
      }
    }
  });
  context.globalAlpha = 1;
}

// her light as it flares up stands behind her, so the pale of her face keeps the dark line round it
export function drawFlare(painter, shot) {
  const { x, y } = shot;
  const left = leftOf(shot);
  const wide = AP_KINDLE.to * (1 + (1 - left) * 0.3);
  drawHalo(painter, { x, y: y - 24, wide: wide * 1.7, alpha: left });
  drawGhostLight(painter, { x, y: y - 28, wide, alpha: left });
  const ring = { x, y, wide, tall: wide * FLAT, width: 3 };
  drawRing(painter.context, { ...ring, color: AP_COLORS.heart, alpha: left });
  drawRays(painter.context, shot, { alpha: RAYS.alpha });
}

// a few thin rays of it go up before her, to either side of her face
export const drawFlareRays = ({ context }, shot) =>
  drawRays(context, shot, { from: BY_HER.off, alpha: BY_HER.alpha });

import { AP_COLORS } from '../../art/ap-colors.js';
import { LURE_HUSH } from '../../art/lure-colors.js';
import { drawFx } from '../scene/ambient/fx-sprite.js';
import { drawGlow } from '../scene/lure-stamps.js';
import { PIXEL, ellipseRows, fillRows, ringRows, snap } from './fine-pixels.js';

const HUES = {
  cold: AP_COLORS.halo,
  turned: AP_COLORS.turned,
  warm: [AP_COLORS.warmRim, AP_COLORS.warm],
};
// gold added onto these blue-green stones comes out lime, so it is laid over them, and only this much
// of it added
const LAID = { warm: 0.22 };
// a light that swells and shrinks goes through few sizes, each made once (lure-stamps.js)
const SIZES = 8;
// whole world pixels, so a ring's rows are worked out once a size
const rowsBySize = new Map();

const stepped = (size) => Math.max(SIZES, Math.round(size / SIZES) * SIZES);

export function rowsOf(wide, tall, ring = 0) {
  const [rx, ry] = [Math.max(0.5, Math.round(wide)), Math.max(0.5, Math.round(tall * 2) / 2)];
  const key = `${rx}|${ry}|${ring}`;
  if (!rowsBySize.has(key)) {
    rowsBySize.set(key, ring ? ringRows(rx, ry, ring) : ellipseRows(rx, ry));
  }

  return rowsBySize.get(key);
}

export function drawRing(context, { x, y, wide, tall, width = 1, color, alpha = 1 }) {
  context.globalAlpha = alpha;
  context.fillStyle = color;
  fillRows(context, { x, y, rows: rowsOf(wide, tall, width) });
  context.globalAlpha = 1;
}

// a light of hers made in code, as soft as her far one on the road
export function drawHalo(painter, { x, y, wide, tall = wide, alpha = 1, hue = 'cold' }) {
  const [width, height] = [stepped(wide * 2), stepped(tall * 2)];
  const glow = {
    name: `ghost|${width}|${height}|${hue}`,
    ...{ x, y, width, height, alpha },
    power: 1.3,
    loose: true,
    ramp: HUES[hue],
  };
  if (LAID[hue]) {
    drawGlow(painter, { ...glow, blend: 'source-over' });
  }

  drawGlow(painter, { ...glow, alpha: alpha * (LAID[hue] ?? 1) });
}

// the dusk she brings with her, so her light shows before a pale sky too
export function drawHush(painter, { x, y, wide, alpha }) {
  const size = stepped(wide * 2);
  const box = { x, y, width: size, height: size, alpha };
  drawGlow(painter, {
    ...box,
    name: `ghost-hush|${size}`,
    power: 0.8,
    ramp: LURE_HUSH,
    blend: 'source-over',
  });
}

// one of the road's painted lights (its backdrop's `fx`) by its middle; false while it is missing, so
// whoever draws it can make its own
export function drawPainted(painter, fx, name, place) {
  const { x, y, alpha = 1, flip = false, foot = false, blend } = place;
  const image = fx?.[name]?.image;

  return Boolean(
    image &&
    drawFx(painter, fx, name, {
      x: Math.round(x) - (image.width >> 1),
      y: Math.round(y) - (foot ? image.height : image.height >> 1),
      alpha: Math.min(1, alpha),
      flip,
      blend,
    }),
  );
}

// the small hot heart of a light: a cross of pale round a white pixel or four
export function drawHeart(context, { x, y, size = 2, color = AP_COLORS.heart }) {
  const left = snap(x);
  const top = snap(y);
  context.fillStyle = color;
  context.fillRect(left - size * PIXEL, top - PIXEL, size * 2 * PIXEL, PIXEL * 2);
  context.fillRect(left - PIXEL, top - size * PIXEL, PIXEL * 2, size * 2 * PIXEL);
  context.fillStyle = AP_COLORS.white;
  context.fillRect(left - PIXEL, top - PIXEL, PIXEL * 2, PIXEL * 2);
}

export function drawGhostLight(painter, { x, y, wide, alpha = 1 }) {
  drawHalo(painter, { x, y, wide, alpha });
  drawHeart(painter.context, { x, y, size: wide > 14 ? 4 : 3 });
}

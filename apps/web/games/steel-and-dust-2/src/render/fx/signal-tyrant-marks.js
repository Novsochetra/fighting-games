import { SIGNAL_TYRANT_COLORS } from '../../art/tyrant-colors.js';
import { PIXEL, ellipseRows, fillRows, fineRect, flicker, ringRows } from './fine-pixels.js';

const { shade, heart, glow, light, ember, deep } = SIGNAL_TYRANT_COLORS;
const DEEP = 4;
const UNDER = 1.5;
const SOON = 0.72;
const POSTS = 6;

export function drawFloorMark({ context }, { x, floor, half, share, tick }) {
  const y = floor + UNDER;
  const isBright = share <= SOON || (tick >> 1) % 2 === 0;
  context.globalAlpha = 0.66;
  context.fillStyle = shade;
  fillRows(context, { x, y, rows: ellipseRows(half + 1.5, DEEP + 1.5) });

  context.globalAlpha = 0.5 + share * 0.4;
  context.fillStyle = isBright ? light : ember;
  fillRows(context, { x, y, rows: ellipseRows(half * share, DEEP * share) });

  context.globalAlpha = 1;
  context.fillStyle = isBright ? glow : light;
  fillRows(context, { x, y, rows: ringRows(half, DEEP, 2) });

  context.fillStyle = isBright ? heart : light;
  for (const side of [-1, 1]) {
    const left = side < 0 ? x - half : x + half - PIXEL * 2;
    fineRect(context, { x: left, y: y - POSTS, width: PIXEL * 2, height: POSTS });
  }
}

const TOP = -60;
// from its edge in: how much of its width, how strongly, and in which ink
const LAYERS = [
  [1, 0.34, deep],
  [0.84, 0.5, ember],
  [0.62, 0.78, light],
  [0.4, 0.92, glow],
  [0.2, 1, heart],
];
const STREAKS = 6;

function drawStreaks(context, { x, floor, half, tick }) {
  const tall = floor - TOP;
  context.fillStyle = heart;
  for (let i = 0; i < STREAKS; i++) {
    const beat = Math.floor((tick + i * 5) / 11);
    const age = (tick + i * 5) % 11;
    const aside = (flicker(i + 3, beat) - 0.5) * half * 1.7;
    const y = TOP + tall * flicker(i + 17, beat) * 0.6 + age * 14;
    const height = Math.min(18 + i * 5, floor - y);
    if (height > 0) {
      fineRect(context, { x: x + aside, y, width: PIXEL, height });
    }
  }
}

export function drawLightColumn({ context }, { x, floor, half, share, tick }) {
  const shiver = tick % 4 < 2 ? 0 : PIXEL;
  for (const [wide, alpha, ink] of LAYERS) {
    const reach = half * wide * share + shiver;
    context.globalAlpha = alpha;
    context.fillStyle = ink;
    fineRect(context, { x: x - reach, y: TOP, width: reach * 2, height: floor - TOP });
  }

  context.globalAlpha = 1;
  drawStreaks(context, { x, floor, half: half * share, tick });
  context.fillStyle = light;
  fillRows(context, { x, y: floor, rows: ringRows((half + 9) * share, 5 * share, 3) });
  context.fillStyle = heart;
  fillRows(context, { x, y: floor, rows: ellipseRows((half + 3) * share, 3 * share) });
}

export function drawThreadOfColumn({ context }, { x, floor, tick }) {
  context.globalAlpha = 0.5;
  context.fillStyle = light;
  for (let y = TOP - ((tick * 3) % 12); y < floor; y += 12) {
    fineRect(context, { x: x - PIXEL / 2, y, width: PIXEL, height: Math.min(7, floor - y) });
  }

  context.globalAlpha = 1;
}

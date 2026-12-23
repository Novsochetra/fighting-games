import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_STONES } from '../../data/ap.js';
import { STONE_LANDS } from '../../sim/bosses/ap-times.js';
import { flicker, fineRect, inLight } from './fine-pixels.js';
import { drawPainted, drawRing } from './ghost-glow.js';

const [LIGHT, MID, DARK] = AP_COLORS.stone;
const WIDE = 22;
const TALL = 16;
const FADES = 10;
const COLUMN_FRAMES = 4;

// [across from its middle, up from its foot, width, height, tone] of a squared block with a chipped
// corner, lit from the upper left
const WHOLE = [
  [-11, 16, 22, 16, DARK],
  [-10, 15, 20, 13, MID],
  [-10, 15, 18, 2, LIGHT],
  [-10, 13, 2, 9, LIGHT],
  [2, 9, 6, 1, DARK],
  [-5, 6, 9, 1, DARK],
  [7, 16, 4, 3, DARK],
];
const BROKEN = [
  [-13, 7, 12, 7, DARK],
  [-12, 6, 10, 4, MID],
  [-12, 6, 9, 1, LIGHT],
  [1, 9, 11, 9, DARK],
  [2, 8, 9, 6, MID],
  [2, 8, 8, 1, LIGHT],
  [-3, 3, 6, 3, DARK],
  [-2, 3, 4, 1, LIGHT],
];

function drawParts(context, parts, { x, y }) {
  for (const [across, up, width, height, color] of parts) {
    context.fillStyle = color;
    fineRect(context, { x: x + across, y: y - up, width, height });
  }
}

// the light that lifts it, brightest at the floor, in columns that flicker apart
function drawColumn(painter, stone, { fx }) {
  const { context } = painter;
  const { x, y, floor, time } = stone;
  const left = 1 - Math.max(0, time - AP_STONES.rise) / AP_STONES.hang;
  if (left <= 0) {
    return;
  }

  const frame = `ap-column-${(time >> 2) % COLUMN_FRAMES}`;
  if (drawPainted(painter, fx, frame, { x, y: floor, alpha: left, foot: true })) {
    return;
  }

  inLight(context, () => {
    for (let i = 0; i < WIDE / 2; i++) {
      const bright = flicker(i + stone.x, time >> 2);
      context.globalAlpha = (0.1 + 0.22 * bright) * left;
      context.fillStyle = bright > 0.6 ? AP_COLORS.pale : AP_COLORS.jade;
      const top = y - TALL * bright;
      fineRect(context, { x: x - WIDE / 2 + i * 2, y: top, width: 1, height: floor - top });
    }
  });
  context.globalAlpha = 1;
}

// its shadow on the floor, darker as it gets ready to drop, ringed by her light
export function drawStoneMark(painter, stone) {
  const { context } = painter;
  const { x, floor, time } = stone;
  if (time > STONE_LANDS) {
    return;
  }

  const near = Math.min(1, time / AP_STONES.rise);
  const half = AP_STONES.half + 3;
  context.globalAlpha = 0.35 + 0.35 * near;
  context.fillStyle = AP_COLORS.under;
  fineRect(context, { x: x - half, y: floor - 1, width: half * 2, height: 3 });
  const blink = time > AP_STONES.rise ? (time >> 1) & 1 : (time >> 3) & 1;
  const color = blink ? AP_COLORS.heart : AP_COLORS.jade;
  drawRing(context, { x, y: floor, wide: half + 2, tall: 3.5, color, alpha: 0.9 });
}

const isPainted = (painter, lights, stone, { broken, alpha = 1 }) =>
  drawPainted(painter, lights.fx, `dress/heap-stone-${stone.look}${broken ? '-broken' : ''}`, {
    x: stone.x,
    y: broken ? stone.floor + 1 : stone.y + 1,
    ...{ alpha, foot: true, blend: 'source-over' },
  });

export function drawStone(painter, stone, lights) {
  const { context } = painter;
  const { time, floor } = stone;
  if (time <= STONE_LANDS) {
    drawColumn(painter, stone, lights);
    if (!isPainted(painter, lights, stone, { broken: false })) {
      drawParts(context, WHOLE, stone);
    }

    return;
  }

  const left = STONE_LANDS + AP_STONES.lies - time;
  const alpha = Math.min(1, Math.ceil((left / FADES) * 4) / 4);
  if (!isPainted(painter, lights, stone, { broken: true, alpha })) {
    context.globalAlpha = alpha;
    drawParts(context, BROKEN, { x: stone.x, y: floor });
    context.globalAlpha = 1;
  }
}

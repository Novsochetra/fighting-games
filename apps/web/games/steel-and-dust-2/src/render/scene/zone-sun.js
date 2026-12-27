import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawStamped } from '../stamps.js';

const SUN_WIDTH = 180;
const SUN_STEP = 12;
const SUN_ROWS = [
  [0, 60, 0.5],
  [60, 130, 1],
  [130, VIEW_HEIGHT, 0.5],
];

const RINGS = [0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1];
// how a round glow gives way, from its middle out in even rings: one round a row of its own more softly
const ROUND = { row: 95, reach: 236, rings: [1, 80 / 255, 0] };
const ROUND_ITS_ROW = { reach: 220, rings: RINGS.map((ring) => (1 - ring) ** 2) };

function drawBands({ context }, { color, alpha, side }) {
  context.fillStyle = color;
  for (let x = 0; x < SUN_WIDTH; x += SUN_STEP) {
    const share = 1 - x / SUN_WIDTH;
    const left = side === 'left' ? x : VIEW_WIDTH - x - SUN_STEP;
    for (const [top, bottom, strength] of SUN_ROWS) {
      context.globalAlpha = alpha * share * share * strength;
      context.fillRect(left, top, SUN_STEP, bottom - top);
    }
  }
}

const alphaHex = (share) =>
  Math.round(share * 255)
    .toString(16)
    .padStart(2, '0');

const seeThrough = (color, share) => (share === 1 ? color : `${color}${alphaHex(share)}`);

function drawRound(painter, { color, alpha, side, row, reach, rings }) {
  painter.context.globalAlpha = alpha;

  // made once: a gradient made and filled anew every frame doubled the work of a phone's GPU
  const isLeft = side === 'left';
  drawStamped(painter, {
    key: `sun|${color}|${side}|${row}`,
    x: isLeft ? 0 : VIEW_WIDTH - reach,
    y: 0,
    width: reach,
    height: VIEW_HEIGHT,
    resolution: RENDER_SCALE,

    draw: (context, x, y) => {
      const middle = [isLeft ? x : x + reach, y + row];
      const glow = context.createRadialGradient(...middle, 0, ...middle, reach);
      rings.forEach((share, i) =>
        glow.addColorStop(i / (rings.length - 1), seeThrough(color, share)),
      );

      context.fillStyle = glow;
      context.fillRect(x, y, reach, VIEW_HEIGHT);
    },
  });
}

// the low sun's glow along the screen's right edge, or its left, strongest a little above the middle.
// Over a smooth sky its steps show as squares, so a grade may ask for one round fall of light instead
// (`sun`'s fourth entry, 'round'), or for one round the row the sun stands on (`sunAt`)
export function drawSun(painter, { sun: [, , side, look], sunAt }, light) {
  if (sunAt !== undefined) {
    drawRound(painter, { ...light, side, ...ROUND_ITS_ROW, row: sunAt });
  } else if (look === 'round') {
    drawRound(painter, { ...light, side, ...ROUND });
  } else {
    drawBands(painter, { ...light, side });
  }
}

import { VIEW_WIDTH } from '../../../config.js';
import { hashInt, shareOver } from '../../../lib/math.js';
import { bakedOnce } from './sun-pictures.js';
import { biteOf } from './sun-phase.js';

// each tone of the band from the horizon up: [rows, cover]
const TONES = [
  [9, 0.95],
  [8, 0.85],
  [8, 0.6],
  [8, 0.34],
];
// a tone goes over into the one above it in so many rows of level dashes, fewer and shorter as they rise
const DASHED = 5;
const RISE = TONES.reduce((sum, [rows]) => sum + rows, 0) + DASHED;

function dashRow(context, { y, share, seed }) {
  for (let x = -(hashInt(seed) % 40), i = 1; x < VIEW_WIDTH; i++) {
    const dash = Math.round((8 + (hashInt(seed + i * 3) % 46)) * share) + 3;
    context.fillRect(x, y, dash, 1);
    x += dash + Math.round((6 + (hashInt(seed + i * 5) % 50)) * (1 - share)) + 2;
  }
}

function layTone(context, { tone, foot, rows }) {
  context.fillRect(0, foot - rows, VIEW_WIDTH, rows);
  for (let row = 0; row < DASHED; row++) {
    const share = 1 - (row + 1) / (DASHED + 1);
    dashRow(context, { y: foot - rows - 1 - row, share, seed: tone * 97 + row * 13 });
  }
}

// far beyond the shade the day goes on: a low band of amber all round the sky's foot, and on down behind
// whatever stands before it. It comes up from under the horizon as the last of the sun goes
function bakeBand(eclipse, colors, below) {
  const canvas = eclipse.createCanvas(VIEW_WIDTH, RISE + below);
  const context = canvas.getContext('2d');

  let foot = RISE;
  TONES.forEach(([rows, cover], tone) => {
    context.globalAlpha = cover;
    context.fillStyle = colors.horizon[tone];
    layTone(context, { tone, foot, rows });
    foot -= rows;
  });

  context.globalAlpha = TONES[0][1];
  context.fillStyle = colors.horizon[0];
  context.fillRect(0, RISE, VIEW_WIDTH, below);

  return canvas;
}

export const horizonShare = ({ from, to }, phase) => shareOver([from, to], biteOf(phase));

export function drawHorizon(context, eclipse, { phase, colors }) {
  const { row, below, cover = 1, ...when } = eclipse.horizon;
  const share = horizonShare(when, phase);
  if (share <= 0) {
    return;
  }

  const make = () => bakeBand(eclipse, colors, below);
  const low = Math.round((1 - share) * RISE);
  context.globalAlpha = Math.min(1, share * 4) * cover;
  context.drawImage(bakedOnce(eclipse, 'horizon', { key: 0, make }), 0, row - RISE + low);
  context.globalAlpha = 1;
}

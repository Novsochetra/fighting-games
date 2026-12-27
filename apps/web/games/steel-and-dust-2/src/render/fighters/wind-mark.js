import { FX_COLORS } from '../../art/fx-colors.js';
import { trait } from '../scene/ambient/motion.js';

// the glow lies on the lit top of the floor and runs out past the blow at both ends: three steps of it, one in the other,
// each a tone, how wide it is, its rows and how dense
const RUNS_OUT = 14;
const STEPS = [
  { tone: 0, wide: 1, rows: [0, 5], alpha: 0.42 },
  { tone: 1, wide: 0.84, rows: [1, 4], alpha: 0.62 },
  { tone: 2, wide: 0.6, rows: [2, 3], alpha: 0.9 },
];
// how a row of it comes apart at its ends: the gaps and the pieces after them, outward
const FRAYS = [
  [1, 5],
  [2, 3],
  [3, 2],
];
const GRAINS = 26;
const GRAIN_TICKS = 18;

function drawRow(painter, { middle, half, y }) {
  painter.rect(middle - half, y, half * 2, 1);
  let out = half;
  for (const [gap, piece] of FRAYS) {
    painter.rect(middle + out + gap, y, piece, 1);
    painter.rect(middle - out - gap - piece, y, piece, 1);
    out += gap + piece;
  }
}

function drawGlow(painter, { from, width, floor, share }) {
  const middle = Math.round(from + width / 2);
  for (const { tone, wide, rows, alpha } of STEPS) {
    const reach = (width / 2 + RUNS_OUT) * wide * (0.45 + 0.55 * share);
    painter.alpha(alpha * (0.5 + 0.5 * share)).use(FX_COLORS.windWarn[tone]);
    for (let row = rows[0]; row < rows[1]; row++) {
      const isRim = row === rows[0] || row === rows[1] - 1;
      drawRow(painter, { middle, half: Math.round(reach * (isRim ? 0.88 : 1)), y: floor + row });
    }
  }

  painter.alpha(1);
}

function drawBlown(painter, { from, width, floor, share, time, facing }) {
  const start = facing > 0 ? from : from + width;
  for (let i = 0; i < GRAINS * share; i++) {
    const way =
      ((time * (0.7 + 0.6 * trait(i, 1)) + trait(i, 2) * GRAIN_TICKS) % GRAIN_TICKS) / GRAIN_TICKS;
    const x = start + facing * (trait(i, 3) * width * 0.5 + way * (width * 0.5 + RUNS_OUT));
    const hop = Math.round(Math.sin(way * Math.PI) * (1 + 6 * trait(i, 4) * share));
    painter
      .use(i % 3 ? FX_COLORS.dustHighlight : FX_COLORS.dustRimDim)
      .rect(x, floor - 1 - hop, 1 + Math.round(3 * trait(i, 5) * (1 - way)), 1);
  }
}

// for a move with `marks: 'wind'`
export function drawWindMark(painter, { from, width, floor, progress, time, facing }) {
  const beat = (time >> 2) & 1 ? 0.25 : 0;
  drawGlow(painter, { from, width, floor, share: Math.min(1, progress + beat) });
  drawBlown(painter, { from, width, floor, share: 0.35 + 0.65 * progress, time, facing });
}

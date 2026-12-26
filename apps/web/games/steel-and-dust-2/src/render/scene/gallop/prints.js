import { drawLakeFrame } from '../lake-sprites.js';

// what a print is drawn with: a frame lasts so many ticks, with how much of it is left in each, how far
// under its own row it lies
const RING = { name: 'npHoofRings', ticks: 11, alphas: [0.95, 0.85, 0.6, 0.35], sunk: 1 };
const THROWN = {
  spray: { name: 'npHoofSpray', ticks: 5, alphas: [0.9, 0.9, 0.9, 0.9], sunk: 1 },
  fan: { name: 'npSprayFan', ticks: 5, alphas: [1, 1, 1, 1, 1, 1], sunk: 2 },
  great: { name: 'npGreatSpray', ticks: 5, alphas: [1, 1, 1, 1, 1, 1, 1, 1], sunk: 2 },
};

export function drawPrints(context, { prints, sheets, kind }) {
  for (const print of prints) {
    const look = kind === 'ring' ? RING : THROWN[print.kind];
    const frame = look ? Math.floor(print.time / look.ticks) : 0;
    const alpha = look?.alphas[frame];
    if (alpha) {
      const { x, y, facing } = print;
      context.globalAlpha = alpha;
      drawLakeFrame(context, sheets, { name: look.name, frame, x, y: y + look.sunk, facing });
    }
  }

  context.globalAlpha = 1;
}

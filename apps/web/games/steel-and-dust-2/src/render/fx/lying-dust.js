import { FX_SPRITES } from '../../data/fx-sprites.js';
import { fxFrameAt } from './fx-sheets.js';

// while a blow shakes or zooms the picture the runs lie on fractions of a pixel, and what is behind them would show as a
// hair between each two: the last column of one goes on under the next
const LAP = 0.5;

function isOffGrid(context) {
  const { a: scale = 1, e: left = 0 } = context.getTransform?.() ?? {};

  return !Number.isInteger(scale) || !Number.isInteger(left);
}

// a burst of dust that `lies` on the floor under it, run by run (sim/fx/dust-runs.js), at a pixel to a world pixel
export function drawLyingDust(painter, sheets, { sprite, time, x, y, lies }) {
  if (!sheets.ready[sprite]) {
    return;
  }

  const { context } = painter;
  const image = sheets.images[sprite];
  const { frameWidth, frameHeight, anchorX, anchorY } = FX_SPRITES[sprite];
  const left = fxFrameAt(sprite, time) * frameWidth + anchorX;
  const laps = isOffGrid(context);
  for (const { from, to, shift, floor, tall = frameHeight } of lies) {
    const foot = Math.min(frameHeight, anchorY + 1 + floor - shift);
    const top = Math.max(0, foot - tall);
    const [wide, high] = [to - from, foot - top];
    const row = y - anchorY + shift + top;
    if (high > 0) {
      context.drawImage(image, left + from, top, wide, high, x + from, row, wide, high);
    }

    if (high > 0 && laps) {
      context.drawImage(image, left + to - 1, top, 1, high, x + to - LAP, row, 1, high);
    }
  }
}

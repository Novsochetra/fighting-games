import { RENDER_SCALE } from '../../config.js';
import { fxLength } from '../../data/fx-sprites.js';
import { drawFxFrame, fxFrameAt, onScreenPixels } from '../fx/fx-sheets.js';

export function drawSweeps(painter, sheets, sweeps) {
  const { context } = painter;
  for (const { sprite, x, y, facing, time, turned } of sweeps) {
    context.save();
    context.translate(onScreenPixels(x, RENDER_SCALE), onScreenPixels(y, RENDER_SCALE));
    context.scale(1, turned ? -1 : 1);
    drawFxFrame(painter, sheets, {
      name: sprite,
      frame: fxFrameAt(sprite, time),
      x: 0,
      y: 0,
      facing,
    });
    context.restore();
  }
}

export function drawBlowBursts(painter, sheets, { bursts, tickCount }) {
  for (const { sprite, x, y, facing, born } of bursts) {
    const age = tickCount - born;
    if (age < fxLength(sprite)) {
      drawFxFrame(painter, sheets, { name: sprite, frame: fxFrameAt(sprite, age), x, y, facing });
    }
  }
}

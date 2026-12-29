import { FX_SPRITES } from '../../data/fx-sprites.js';
import { drawFxFrame } from './fx-sheets.js';

export function drawSmokePot(painter, pot, sheets) {
  const { frames, ticks } = FX_SPRITES.smokePot;

  drawFxFrame(painter, sheets, {
    name: 'smokePot',
    frame: Math.floor(pot.time / ticks) % frames,
    x: pot.x,
    y: pot.y,
    facing: pot.direction,
  });
}

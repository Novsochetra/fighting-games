import { FX_SPRITES } from '../../data/fx-sprites.js';
import { drawFxFrame } from './fx-sheets.js';

export function drawStoneSack(painter, sack, sheets) {
  const { frames, ticks } = FX_SPRITES.bcSack;
  const frame = Math.floor(sack.time / ticks) % frames;
  drawFxFrame(painter, sheets, {
    name: 'bcSack',
    frame,
    x: sack.x,
    y: sack.y,
    facing: sack.direction,
  });
}

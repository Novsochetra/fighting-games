import { VIEW_HEIGHT } from '../../../config.js';
import { FX_SPRITES } from '../../../data/fx-sprites.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';

// each flame's strip has the short ones of a part that hovers, then as many long ones of a part that is driven.
// The flame ends where it meets the floor
export function drawJet(painter, sheets, { x, y, way, time, full, floor, facing = 1 }) {
  const name = `hiveTitanJet${way}`;
  const { frames, ticks } = FX_SPRITES[name];
  const half = frames / 2;
  const frame = (Math.floor(time / ticks) % half) + (full ? half : 0);

  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(Math.round(x) - VIEW_HEIGHT, 0, VIEW_HEIGHT * 2, Math.round(floor) + 1);
  context.clip();
  drawFxFrame(painter, sheets, { name, frame, x, y, facing });
  context.restore();
}

import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { point } from '../painter.js';
import { drawFxFrame } from './fx-sheets.js';

// a road may have a picture of its own for a thrown knife (`knifeLook` on its mission)
function drawRoadKnife(painter, { look, x, y, time, direction }, sheets) {
  const { frames, ticks } = FX_SPRITES[look];
  const frame = Math.floor(time / ticks) % frames;
  drawFxFrame(painter, sheets, { name: look, frame, x, y, facing: direction });
}

export function drawKnife(painter, knife, sheets) {
  if (knife.look) {
    drawRoadKnife(painter, knife, sheets);

    return;
  }

  const angle = knife.time * 0.55 * knife.direction;
  const cos = Math.cos(angle);
  const sin = Math.sin(angle);
  const tip = point(knife.x + cos * 4, knife.y + sin * 4);
  painter.use(COLORS.outline).line(point(knife.x - cos * 4, knife.y - sin * 4), tip, 3);
  painter.use(knife.color).line(point(knife.x - cos * 1, knife.y - sin * 1), tip, 1);
  const handle = knife.side === 'player' ? COLORS.gold : FX_COLORS.knifeHandle;
  painter.use(handle).rect(knife.x - cos * 3 - 0.5, knife.y - sin * 3 - 0.5, 2, 2);
}

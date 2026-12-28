import { WALL_SOLDIER_COLORS as COLORS } from '../../art/wall-soldier-colors.js';
import { drawEnemyFrame } from '../fighters/enemy-sprites.js';

export function drawStoneGlow(painter, sheets, { fighter, at, tickCount }) {
  if (!(fighter.quickened > 0)) {
    return;
  }

  const { context } = painter;
  const beat = 0.1 + 0.08 * Math.sin(tickCount * 0.35);
  context.save();
  context.globalCompositeOperation = 'lighter';
  painter.alpha(beat * Math.min(1, fighter.quickened / 40));
  drawEnemyFrame(painter, sheets, { ...at, tint: COLORS.seam });
  context.restore();
}

import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';

const DEPTH = 3;

export function drawDangerMark(painter, { x, y, width, depth = DEPTH, strength, lit }) {
  painter.alpha(strength * (lit ? 0.6 : 0.3));
  painter.use(COLORS.red).rect(x, y - 2, width, depth);
  painter.use(FX_COLORS.dangerLight).rect(x, y - 2, width, 1);
  painter.alpha(1);
}

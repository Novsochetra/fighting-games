import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';

// `left` is where the screen's left edge lies on what is being drawn
export function layDim(painter, { color, alpha }, left) {
  painter
    .alpha(alpha)
    .use(color)
    .rect(left - 8, -8, VIEW_WIDTH + 16, VIEW_HEIGHT + 16);
  painter.alpha(1);
}

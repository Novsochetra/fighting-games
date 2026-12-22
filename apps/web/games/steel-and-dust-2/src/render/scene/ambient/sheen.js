import { VIEW_WIDTH } from '../../../config.js';

// rain-wet paving: a pale sheen a pixel or two thick along the walk line (`y`), over the screen
export function drawSheen(painter, { effect, colors }) {
  painter.use(colors.rain).alpha(effect.alpha ?? 0.35);
  painter.rect(0, effect.y, VIEW_WIDTH, effect.height ?? 2);
  painter.alpha(1);
}

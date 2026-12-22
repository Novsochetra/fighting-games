import { heightOf, widthOf, write } from './lettering.js';
import { PAINT } from './paint.js';
import { button } from './widgets.js';

const ARROW = { mouse: 22, pad: 22, touch: 30 };

function backArrow(menu, onBack) {
  const { area } = menu;
  const width = ARROW[menu.device] ?? ARROW.mouse;
  const height = width - 2;
  const spot = { id: 'back', x: area.left, y: area.top - 1, width, height, align: 'center' };
  button(menu, { ...spot, label: '◀', cue: 'back', onPress: onBack });

  return width + 9;
}

// The arrow leads back for those with no Esc key.
export function heading(menu, words, { note, onBack } = {}) {
  const { pixels, area } = menu;
  const size = area.width < 520 ? 2 : 3;
  const left = area.left + (onBack ? backArrow(menu, onBack) : 0);
  write(pixels, words, { x: left, y: area.top, size, color: PAINT.bone, edge: PAINT.ink });
  const width = widthOf(words, { size });
  const y = area.top + heightOf(size) + 4;
  pixels.run(left, y, width, PAINT.orange);
  pixels.run(left + width + 3, y, 12, PAINT.orange);

  if (note) {
    const place = { x: area.right, y: area.top + 2, align: 'right' };
    write(pixels, note, { ...place, color: PAINT.bone, edge: PAINT.ink });
  }

  return y + 8;
}

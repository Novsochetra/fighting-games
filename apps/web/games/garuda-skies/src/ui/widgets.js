import { drawCard, drawKeycap, fillCut } from './cards.js';
import { heightOf, widthOf, write } from './lettering.js';
import { PAINT, withOpacity } from './paint.js';

const centerRow = ({ y, height }, size) => y + Math.floor((height - heightOf(size)) / 2);

const labelColor = ({ isFocused, locked }) => {
  if (locked) {
    return PAINT.slate;
  }

  return isFocused ? PAINT.ink : PAINT.bone;
};

export function drawBackplate(
  menu,
  box,
  { isFocused, isDown, shake, tone = PAINT.orange, locked },
) {
  const lift = isFocused && !locked ? 3 : 0;
  const plate = { ...box, x: box.x + lift + shake, y: box.y + (isDown ? 2 : 0) };

  if (isFocused && !locked) {
    fillCut(menu.pixels, { ...plate, x: plate.x + 2, y: plate.y + 2 }, PAINT.ink);
    fillCut(menu.pixels, plate, tone);
  } else {
    drawCard(menu.pixels, { ...plate, line: isFocused ? PAINT.mist : PAINT.slate, grid: false });
  }

  return plate;
}

export function button(menu, { label, note, size = 1, tone, align = 'left', value, ...spot }) {
  const state = menu.spot(spot);
  const plate = drawBackplate(menu, spot, { ...state, tone, locked: spot.locked });
  const color = labelColor({ ...state, locked: spot.locked });
  const y = centerRow(plate, size) - (note ? 6 : 0);
  const isCentered = align === 'center';
  const x = isCentered ? plate.x + Math.floor(plate.width / 2) : plate.x + 10;
  write(menu.pixels, label, { x, y, size, color, align });

  if (note) {
    const under = { x, y: y + heightOf(size) + 5, align };
    write(menu.pixels, note, { ...under, color: state.isFocused ? PAINT.ink : PAINT.mist });
  }

  if (value !== undefined) {
    write(menu.pixels, value, { x: plate.x + plate.width - 12, y, size, color, align: 'right' });
  }

  return state;
}

function stepFrom(menu, onStep, aside) {
  menu.cue('step');
  onStep(aside < 0 ? -1 : 1);
}

export function chooser(menu, { label, value, onStep, wide = 110, ...spot }) {
  const { pixels } = menu;
  const middle = spot.x + spot.width - wide / 2 - 6;
  const state = menu.spot({
    ...spot,
    onStep,
    onPress: () => onStep(1),
    cue: 'step',
    onPoint: ({ x }) => stepFrom(menu, onStep, x - middle),
  });
  const plate = drawBackplate(menu, spot, state);
  const color = labelColor(state);
  const y = centerRow(plate, 1);
  const shift = plate.x - spot.x;
  write(pixels, label, { x: plate.x + 10, y, color });
  write(pixels, value, { x: middle + shift, y, color, align: 'center' });

  if (!spot.locked) {
    const nudge = state.isFocused && menu.time % 0.8 < 0.4 ? 1 : 0;
    const arrow = state.isFocused ? PAINT.ink : PAINT.orange;
    write(pixels, '◀', { x: middle + shift - wide / 2 - nudge, y, color: arrow });
    write(pixels, '▶', { x: middle + shift + wide / 2 - 4 + nudge, y, color: arrow });
  }

  return state;
}

const HINTS = {
  mouse: { move: 'Arrows', accept: 'Enter', back: 'Esc', cycle: 'Q E' },
  pad: { move: 'Stick', accept: 'A', back: 'B', cycle: 'LB RB' },
};

export function hints(menu, words) {
  const names = HINTS[menu.device];
  if (!names) {
    return;
  }

  const { pixels, area } = menu;
  const y = area.bottom - 9;
  const items = Object.entries(words).map(([key, label]) => ({
    key: names[key],
    label,
    keyWidth: widthOf(names[key]) + 6,
  }));
  const total = items.reduce((sum, { label, keyWidth }) => sum + keyWidth + widthOf(label) + 16, 0);
  pixels.box([area.left - 4, y - 3, total - 4, 15], withOpacity(PAINT.ink, 0.66));

  let { left } = area;
  for (const { key, label, keyWidth } of items) {
    drawKeycap(pixels, { x: left, y, width: keyWidth });
    write(pixels, key, { x: left + 3, y: y + 1, color: PAINT.ink });
    write(pixels, label, { x: left + keyWidth + 4, y: y + 1, color: PAINT.bone });
    left += keyWidth + widthOf(label) + 16;
  }
}

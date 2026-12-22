import { drawCard, drawKeycap } from '../ui/cards.js';
import { widthOf, write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { heading } from '../ui/heading.js';
import { button, hints } from '../ui/widgets.js';

const WAYS = [
  ['', 'Mouse', 'Keys', 'Pad', 'Touch'],
  ['Steer', 'Move', 'Arrows', 'Left stick', 'Left stick'],
  ['Afterburner', 'Hold left', 'Shift', 'RT', 'Boost'],
  ['Barrel roll', 'Click left', 'Q  E', 'A', 'Roll'],
  ['Missile', 'Click right', 'F', 'X', 'Fire'],
  ['Change view', 'Space', 'Space', 'Y', 'View'],
  ['Pause', 'Esc', 'Esc', 'Start', 'II'],
];

const TIPS = [
  'Your gun fires alone when a rival is in your sights.',
  'Hold a rival in view to lock on. Then fire.',
  'A missile is on you? Roll when it is close.',
  'You cannot crash. The jet pulls up by itself.',
];

function drawTable(menu, { x, y, width, step }) {
  const { pixels } = menu;
  const first = Math.min(92, width * 0.22);
  const across = (width - first) / 4;
  WAYS.forEach((cells, row) => {
    const top = y + row * step;
    cells.forEach((words, column) => {
      const left = column ? x + first + (column - 1) * across : x;
      if (row && column) {
        drawKeycap(pixels, { x: left, y: top - 1, width: widthOf(words) + 6 });
      }

      const colors = [row ? PAINT.gold : PAINT.mist, row ? PAINT.ink : PAINT.mist];
      write(pixels, words, {
        x: left + (row && column ? 3 : 0),
        y: top,
        color: colors[Number(column > 0)],
      });
    });
  });
}

export const help = {
  focus: 'back',
  backdrop: 'attract',

  draw(menu, app) {
    const { pixels, area } = menu;
    const top = heading(menu, 'How to fly');
    const height = area.isPhone ? 34 : 24;
    const base = area.bottom - height - (area.isPhone ? 0 : 16);
    const box = { x: area.left, y: top + 2, width: area.width, height: base - top - 8 };
    const step = Math.min(24, Math.floor((box.height - 62) / WAYS.length));
    drawCard(pixels, { ...box, grid: false });
    drawTable(menu, { x: box.x + 12, y: box.y + 10, width: box.width - 24, step });

    TIPS.forEach((words, i) => {
      const y = box.y + 14 + WAYS.length * step + i * 12;
      if (y < box.y + box.height - 9) {
        pixels.box([box.x + 12, y + 1, 4, 4], PAINT.orange);
        write(pixels, words, { x: box.x + 22, y, color: PAINT.bone });
      }
    });

    const back = { id: 'back', x: area.right - 90, y: base, width: 90, height };
    const onPress = () => app.goBack();
    button(menu, { ...back, label: 'Back', align: 'center', cue: 'back', onPress });
    menu.listen({ back: onPress });
    hints(menu, { back: 'Back' });
  },
};

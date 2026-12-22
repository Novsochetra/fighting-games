import { CODE_LENGTH } from '../app/choices.js';
import { drawCard } from '../ui/cards.js';
import { write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { heading } from '../ui/heading.js';
import { button, hints } from '../ui/widgets.js';

// The live service's own letters: none that look alike.
const LETTERS = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';
const ACROSS = 11;
const ACROSS_UPRIGHT = 6;
const ERASE_KEYS = 2;

const letterOf = (code) => {
  const letter = code.replace(/^(Key|Digit|Numpad)/, '');

  return letter.length === 1 && LETTERS.includes(letter) ? letter : '';
};

function drawBoxes(menu, app, y) {
  const { pixels, area } = menu;
  const size = 26;
  const left = Math.round(area.middle - (CODE_LENGTH * (size + 5) - 5) / 2);
  for (let i = 0; i < CODE_LENGTH; i++) {
    const x = left + i * (size + 5);
    const isNext = app.choices.typed.length === i;
    const line = isNext ? PAINT.orange : PAINT.slate;
    drawCard(pixels, { x, y, width: size, height: 30, line, grid: false });
    const place = { x: x + size / 2 + 1, y: y + 8, size: 2, align: 'center' };
    write(pixels, app.choices.typed[i] ?? ' ', { ...place, color: PAINT.gold });
    if (isNext && menu.time % 0.8 < 0.45) {
      pixels.box([x + 8, y + 23, size - 16, 2], PAINT.orange);
    }
  }
}

export const code = {
  focus: 'letterA',
  backdrop: 'attract',

  enter: (app) => {
    app.choices.typed = '';
  },

  draw(menu, app) {
    const { area } = menu;
    const { choices } = app;
    const top = heading(menu, 'Room code', { onBack: () => app.go('online') });
    drawBoxes(menu, app, top + 4);

    const across = area.isUpright ? ACROSS_UPRIGHT : ACROSS;
    const rows = Math.ceil((LETTERS.length + ERASE_KEYS) / across);
    const room = area.bottom - (area.isPhone ? 2 : 18) - top - 42;
    const height = Math.min(30, Math.floor(room / rows) - 4);
    const width = Math.min(38, Math.floor(area.width / across) - 4);
    const left = Math.round(area.middle - (across * (width + 4) - 4) / 2);
    const keyAt = (i) => ({
      x: left + (i % across) * (width + 4),
      y: top + 42 + Math.floor(i / across) * (height + 4),
      height,
      align: 'center',
      cue: 'step',
    });

    [...LETTERS].forEach((letter, i) => {
      const id = `letter${letter}`;
      button(menu, {
        ...keyAt(i),
        id,
        width,
        label: letter,
        onPress: () => choices.typeLetter(letter),
      });
    });
    const last = { ...keyAt(LETTERS.length), id: 'erase', width: width * 2 + 4, label: 'Erase' };
    button(menu, { ...last, onPress: () => choices.eraseLetter() });

    menu.listen({
      type: (key) => {
        const letter = letterOf(key);
        choices.typeLetter(letter);

        return letter !== '';
      },

      back: () => (choices.typed ? choices.eraseLetter() : app.go('online')),
    });
    hints(menu, { accept: 'Type', back: 'Erase, back' });
  },
};

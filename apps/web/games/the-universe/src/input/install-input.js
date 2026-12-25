import { pressCaps } from '../hud/key-caps.js';
import { installTouch } from './touch.js';

const HELD_KEYS = {
  rise: 'Space',
  sink: 'KeyX',
  boost: 'ShiftLeft',
  noseUp: 'KeyE',
  noseDown: 'KeyX',
};

function touchActions({ ui, game: { keys, stick } }) {
  return {
    press(input) {
      if (HELD_KEYS[input]) {
        keys.add(HELD_KEYS[input]);
      } else {
        ui.run(input);
      }
    },

    release(input) {
      keys.delete(HELD_KEYS[input]);
    },

    lean: (x, y) => Object.assign(stick, { x, y }),
  };
}

// a clicked button keeps the focus, and the next press of Space would click it again and not jump
function returnFocus(document, view) {
  document.addEventListener('click', ({ target, detail }) => {
    const isByPointer = detail > 0;

    if (isByPointer && target.closest('button') && !target.closest('dialog')) {
      view.focus({ preventScroll: true });
    }
  });

  document.addEventListener('pointerup', ({ target }) => {
    if (target.type === 'range') {
      view.focus({ preventScroll: true });
    }
  });
}

export function installInput({ window, layer, view, ui, game }) {
  const { document } = window;

  window.addEventListener('keydown', (event) => {
    pressCaps(document, event.code, true);
    ui.pressKey(event);
  });
  window.addEventListener('keyup', ({ code }) => {
    pressCaps(document, code, false);
    game.keys.delete(code);
  });
  window.addEventListener('blur', () => game.keys.clear());
  returnFocus(document, view);

  return installTouch({ window, layer, ...touchActions({ ui, game }) });
}

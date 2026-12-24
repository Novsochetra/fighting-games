import { installTouch } from './touch.js';

const RISE_KEY = 'Space';

function touchActions({ keys, ground, stick }) {
  return {
    press(input) {
      if (input === 'rise') {
        keys.add(RISE_KEY);
      } else {
        ground.fly = !ground.fly;
      }
    },

    release(input) {
      if (input === 'rise') {
        keys.delete(RISE_KEY);
      }
    },

    lean: (x, y) => Object.assign(stick, { x, y }),
  };
}

export function installInput({ window, layer, ui, game }) {
  window.addEventListener('keydown', (event) => ui.pressKey(event));
  window.addEventListener('keyup', (event) => game.keys.delete(event.code));
  window.addEventListener('blur', () => game.keys.clear());

  return installTouch({ window, layer, ...touchActions(game) });
}

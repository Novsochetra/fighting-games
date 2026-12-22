export const FLIGHT_KEYS = {
  Space: 'view',
  KeyV: 'view',
  KeyF: 'fire',
  ControlLeft: 'fire',
  Enter: 'fire',
  KeyQ: 'rollLeft',
  KeyE: 'rollRight',
  Escape: 'pause',
  KeyP: 'pause',
};

export const HELD_KEYS = {
  ArrowLeft: 'left',
  KeyA: 'left',
  ArrowRight: 'right',
  KeyD: 'right',
  ArrowUp: 'up',
  KeyW: 'up',
  ArrowDown: 'down',
  KeyS: 'down',
  ShiftLeft: 'burner',
  ShiftRight: 'burner',
};

const go = (x, y) => ({ type: 'go', x, y });

export const MENU_KEYS = {
  ArrowLeft: go(-1, 0),
  KeyA: go(-1, 0),
  ArrowRight: go(1, 0),
  KeyD: go(1, 0),
  ArrowUp: go(0, -1),
  KeyW: go(0, -1),
  ArrowDown: go(0, 1),
  KeyS: go(0, 1),
  KeyQ: { type: 'cycle', by: -1 },
  KeyE: { type: 'cycle', by: 1 },
  Enter: { type: 'accept' },
  Space: { type: 'accept' },
  Escape: { type: 'back' },
  Backspace: { type: 'back' },
};

const hasModifier = ({ metaKey, altKey }) => metaKey || altKey;

export function installKeys(window, hears) {
  window.addEventListener('keydown', (event) => {
    if (!hasModifier(event) && hears.press(event)) {
      event.preventDefault();
    }
  });
  window.addEventListener('keyup', (event) => hears.release(event));
}

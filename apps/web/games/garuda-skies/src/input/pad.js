import {
  createPadState,
  firstStandardPad,
  isDown,
  newPresses,
  readDirections,
  rememberButtons,
} from '../../../../packages/input/src/gamepad.js';
import { menuStep } from '../../../../packages/input/src/menu-repeat.js';

const DEAD_ZONE = 0.14;
const FLIGHT_BUTTONS = {
  0: 'roll',
  1: 'roll',
  2: 'fire',
  3: 'view',
  4: 'rollLeft',
  5: 'fire',
  9: 'pause',
};
const MENU_BUTTONS = {
  0: { type: 'accept' },
  1: { type: 'back' },
  4: { type: 'cycle', by: -1 },
  5: { type: 'cycle', by: 1 },
  9: { type: 'accept' },
};
const LISTENED = [0, 1, 2, 3, 4, 5, 9];

const live = (value = 0) => (Math.abs(value) < DEAD_ZONE ? 0 : value);

const menuEvent = ([kind, by]) =>
  kind === 'move' ? { type: 'go', x: 0, y: by } : { type: 'go', x: by, y: 0 };

export function createPad(navigator) {
  const state = createPadState();
  let ticks = 0;

  const read = () => firstStandardPad(navigator.getGamepads?.() ?? []);

  const pressesOf = (pad, names) => {
    const presses = newPresses(pad, state.previous, LISTENED);
    rememberButtons(pad, state, LISTENED);

    return LISTENED.filter((index) => presses[index] && names[index]).map((index) => names[index]);
  };

  return {
    flight: () => {
      const pad = read();
      if (!pad) {
        return null;
      }

      return {
        x: live(pad.axes[0]),
        y: -live(pad.axes[1]),
        burner: isDown(pad, 7) || isDown(pad, 6),
        presses: pressesOf(pad, FLIGHT_BUTTONS),
      };
    },

    menu: () => {
      const pad = read();
      if (!pad) {
        return [];
      }

      ticks += 1;
      const step = menuStep(state, readDirections(pad), ticks);

      return [...pressesOf(pad, MENU_BUTTONS), ...(step ? [menuEvent(step)] : [])];
    },
  };
}

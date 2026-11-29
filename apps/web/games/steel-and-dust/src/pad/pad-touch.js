import { buzz } from '../sim/fx/haptics.js';

// each move's button on a standard pad, as the gamepad reader plays it (src/input/gamepad.js)
export const PAD_BUTTON_OF = { jump: 'a', dash: 'b', light: 'x', heavy: 'y', ult: 'r' };

const STOPS = ['pointerup', 'pointercancel', 'lostpointercapture'];

// the touch pad's controls as a phone pad's buttons: a move presses its button on the game the
// phone joined, a direction its arm of the d-pad, each with the tick under the thumb it has in play
export function createPadTouchActions({ pad, game, audio }) {
  const hold = (button, on) => button && pad.set(button, on);

  return {
    press(action) {
      audio.unlock();
      buzz(game, 'tap');
      hold(PAD_BUTTON_OF[action], true);
    },

    release: (action) => hold(PAD_BUTTON_OF[action], false),

    steer(direction, on) {
      hold(direction, on);

      if (on) {
        buzz(game, 'tap');
      }
    },
  };
}

// SELECT and START, which a player looks for on any pad and no skin draws: each presses its
// button (`data-pad-key`) on the game the phone plays, held as long as the thumb is on it
export function installPadKeys(buttons, { pad, audio }) {
  for (const button of buttons) {
    const key = button.dataset.padKey;
    const hold = (on) => {
      button.classList.toggle('on', on);
      pad.set(key, on);
    };

    button.addEventListener('pointerdown', (event) => {
      event.preventDefault();
      audio.unlock();
      button.setPointerCapture?.(event.pointerId);
      hold(true);
    });

    for (const type of STOPS) {
      button.addEventListener(type, () => hold(false));
    }
  }
}

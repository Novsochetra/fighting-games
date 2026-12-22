import {
  createPadState,
  firstStandardPad,
  isDown,
  newPresses,
  readDirections,
  rememberButtons,
} from '../../../../packages/input/src/gamepad.js';
import { menuStep } from '../../../../packages/input/src/menu-repeat.js';

const WATCHED_BUTTONS = [0, 1, 2, 3, 5, 7, 9, 8];
const PLAY_BUTTONS = { 0: 'jump', 2: 'light', 3: 'heavy', 1: 'dash', 5: 'ult', 7: 'ult' };

function releaseDirections(state, held) {
  for (const key of Object.keys(state.directions)) {
    if (state.directions[key]) {
      state.directions[key] = false;
      held[key] = false;
    }
  }
}

function driveMenus(state, { game, menus, directions, presses, input }) {
  const step = menuStep(state, directions, game.tickCount);
  if (step) {
    menus.navigate(...step);
  }

  // START picks too, as a phone pad's START is the key its player finds first; the pause menu opens
  // on Resume, so START twice still pauses and resumes
  if (presses[0] || presses[9]) {
    menus.navigate('ok');
  }

  if (presses[1] || presses[8]) {
    menus.navigate('back');
  }

  releaseDirections(state, input.held);
}

// up is a jump on the keyboard, so on the pad only the A button jumps
function driveFighter(state, { pad, directions, presses, input }) {
  const { held, pressed } = input;
  for (const [key, down] of Object.entries(directions)) {
    if (down !== state.directions[key]) {
      state.directions[key] = down;
      held[key] = down;
      if (down && key !== 'up') {
        pressed[key] = true;
      }
    }
  }

  for (const [index, action] of Object.entries(PLAY_BUTTONS)) {
    if (presses[index]) {
      pressed[action] = true;
    }

    if (isDown(pad, Number(index))) {
      held[action] = true;
    } else if (state.previous[index]) {
      held[action] = false;
    }
  }

  if (presses[9]) {
    pressed.pause = true;
  }
}

function lostPad(state, input) {
  if (state.connected) {
    state.connected = false;
    releaseDirections(state, input.held);
  }
}

function readPad(state, context) {
  const { pad, ui, menus } = context;
  state.connected = true;
  const directions = readDirections(pad);
  const presses = newPresses(pad, state.previous, WATCHED_BUTTONS);
  if (Object.values(presses).some(Boolean) || Object.values(directions).some(Boolean)) {
    ui.noteInput('pad');
  }

  const read = { ...context, directions, presses };
  if (menus.isOpen()) {
    driveMenus(state, read);
  } else {
    driveFighter(state, read);
  }

  rememberButtons(pad, state, WATCHED_BUTTONS);
}

// the second player's pad drives the second hero and leaves the first pad free for the player;
// the START that took the seat is spent on it
function pollPartner(state, { game, pad, menus, ui, joined }) {
  const input = game.coop?.input;
  if (pad && joined) {
    rememberButtons(pad, state, WATCHED_BUTTONS);
  } else if (pad && input) {
    readPad(state, { game, menus, ui, pad, input });
  } else if (input) {
    lostPad(state, input);
  }
}

// standard mapping: stick or d-pad moves, A jump, X light, Y heavy, B dash, RB/RT ultimate, Start
// pause. Every pad is read once a tick, as a phone pad hands over its taps once a read
export function createGamepadReader({ navigator, game, menus, ui, seat }) {
  const state = createPadState();
  const partnerState = createPadState();

  return {
    state,

    poll() {
      const pads = navigator.getGamepads ? [...navigator.getGamepads()] : [];
      const joined = seat.watch(pads);
      const partnerPad = seat.padOf(pads);
      pollPartner(partnerState, { game, pad: partnerPad, menus, ui, joined });

      const pad = firstStandardPad(pads.filter((one) => one !== partnerPad));
      if (!pad) {
        lostPad(state, game.input);
        return;
      }

      readPad(state, { game, menus, ui, pad, input: game.input });
    },
  };
}

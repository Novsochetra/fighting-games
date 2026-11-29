import { DUSK } from './dusk.js';

// the phone pad (pad/) is Dusk's d-pad and glass buttons on the whole of a phone's screen, each
// giving the button of a standard pad the game reads that move from (src/input/gamepad.js), so a
// phone plays as a gamepad does and steps through the menus as one
const PAD_BUTTON_OF = { jump: 'a', dash: 'b', light: 'x', heavy: 'y', ult: 'r' };

const asPadButtons = (item) =>
  item.kind === 'button'
    ? { ...item, inputs: item.inputs.map((move) => PAD_BUTTON_OF[move]) }
    : item;

// START pauses and opens the menus, so it is a pill, as what runs the game is
const startPill = (at) => ({
  id: 'start',
  kind: 'button',
  inputs: ['start'],
  label: 'START',
  class: 'dusk dusk-start',
  aspect: 0.42,
  size: 84,
  at,
});

const landscape = {
  items: [...DUSK.layouts.landscape.items.map(asPadButtons), startPill({ x: 0.5, y: 1, dy: -48 })],
};

// upright, Dusk's cluster beside its d-pad is too wide for a phone with nothing else on it, so the
// buttons climb above the d-pad, a diamond on the right, and START stands under them
const UPRIGHT_PLACES = {
  dpad: { x: 0, y: 1, dx: 96, dy: -150 },
  heavy: { x: 1, y: 1, dx: -100, dy: -200 },
  light: { x: 1, y: 1, dx: -80, dy: -330 },
  dash: { x: 1, y: 1, dx: -200, dy: -330 },
  jump: { x: 1, y: 1, dx: -140, dy: -460 },
  ult: { x: 1, y: 1, dx: -260, dy: -460 },
};

const portrait = {
  items: [
    ...DUSK.layouts.portrait.items.map((item) => ({
      ...asPadButtons(item),
      at: UPRIGHT_PLACES[item.id],
    })),
    startPill({ x: 1, y: 1, dx: -80, dy: -60 }),
  ],
};

export const PHONE_PAD = {
  id: 'phone',
  name: 'Phone pad',
  about: 'Dusk’s d-pad and glass buttons, a whole phone’s screen of them',
  layouts: { landscape, portrait },
};

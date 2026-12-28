import { buttonWords } from './key-label.js';

const INPUT_BY_DEMO = {
  jump: 'Space',
  dash: 'Shift',
  light: 'J',
  heavy: 'K',
  charge: 'hold K',
  launcher: '↓ + K',
  sweep: '↓ + J',
  rising: '↑ + J',
  pogo: 'Air ↓ + J',
  dive: 'Air ↓ + K',
  ult: 'L',
};

const OWN_INPUTS = {
  touch: {},
  keys: {
    run: '← → / A D',
    jump: 'Space / W',
    light: 'J / Z',
    heavy: 'K / X',
    ult: 'L / U',
  },
  pad: { run: 'Left stick', ult: 'RB / RT' },
};

export const MORE_INPUTS = {
  touch: [['Pause', 'II, top corner']],
  keys: [
    ['Pause', 'Esc / P'],
    ['Full screen', 'F'],
    ['Sound off', 'M'],
  ],
  pad: [['Pause', 'Start']],
};

const STEERS = {
  dpad: { input: 'D-pad', tip: 'Press left or right on the d-pad.' },
  fixed: { input: 'Stick', tip: 'Drag the stick in the bottom-left corner.' },
  float: { input: 'Drag left side', tip: 'Drag anywhere on the left half of the screen.' },
};

const steerOf = ({ stick, dpad }) => STEERS[dpad ? 'dpad' : stick] ?? STEERS.float;

export function controlInput(id, { device, steering }) {
  if (id === 'run' && device === 'touch') {
    return steerOf(steering).input;
  }

  return OWN_INPUTS[device][id] ?? buttonWords(INPUT_BY_DEMO[id], device);
}

export function controlTip({ id, tip }, { device, steering }) {
  if (id === 'run' && device === 'touch') {
    return steerOf(steering).tip;
  }

  if (id === 'dash' && device === 'keys') {
    return `${tip} Tapping a direction twice dashes too.`;
  }

  return buttonWords(tip, device);
}

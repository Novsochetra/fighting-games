import { frames, loops } from './neak-pean-air-kit.js';

// far out on the lake, behind all that stands in it: a ring where a fish has risen, now here, now there
const RISES = [
  [214, 160, 310],
  [402, 141, 40],
];

const rise = ([x, y, phase]) => ({
  frames: [...frames('dress/cw-rise', 4), ...Array(56).fill('air-off')],
  period: 10,
  phase,
  x,
  y: y - 4,
  parallax: 0.05,
});

// the lake's own life, for the scene's far air (neak-pean-life-lake.js)
export const CAUSEWAY_LAKE = [loops('back', RISES.map(rise))];

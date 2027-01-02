import { crunch, metal, thump } from './layers.js';
import { crackle, hum, light as steam, step } from './machine-layers.js';

const siegeJumps = (live, start) => {
  thump(live, { start, from: 104, to: 40, duration: 0.5, volume: 0.2 });
  steam(live, { start, from: 300, to: 1900, attack: 0.06, duration: 0.6, volume: 0.2 });
};

const siegeFalls = (live, start) => {
  steam(live, { start, from: 1500, to: 200, attack: 0.3, duration: 0.14, volume: 0.17 });
};

const siegeLands = (live, start) => {
  step(live, start, { deep: 20, volume: 0.24 });
  thump(live, { start, from: 70, to: 22, duration: 1, volume: 0.22 });
  crunch(live, { start: start + 0.02, duration: 0.7, volume: 0.15, frequency: 480 });
};

const siegeSlumps = (live, start) => {
  step(live, start, { deep: 28, volume: 0.15 });
  hum(live, { start, from: 96, to: 34, duration: 0.9, volume: 0.05 });
  const leaks = { from: 2400, to: 1000, attack: 0.1, duration: 1.2, volume: 0.09 };
  steam(live, { start: start + 0.12, ...leaks });
};

const siegeWakes = (live, start) => {
  hum(live, { start, from: 36, to: 90, duration: 0.7, volume: 0.05 });
  metal(live, { start: start + 0.3, frequencies: [118, 187], duration: 0.3, volume: 0.04 });
};

const siegeRoars = (live, start) => {
  hum(live, { start, from: 54, to: 82, duration: 1.3, volume: 0.09 });
  steam(live, { start, from: 380, to: 1800, attack: 0.2, duration: 1, volume: 0.19 });
  crunch(live, { start, duration: 1, volume: 0.09, frequency: 420 });
  thump(live, { start, from: 88, to: 26, duration: 0.9, volume: 0.19 });
};

const siegeBreaks = (live, start) => {
  thump(live, { start, from: 150, to: 26, duration: 0.9, volume: 0.25 });
  metal(live, { start, frequencies: [87, 139, 223], duration: 0.9, volume: 0.05 });
  crackle(live, start, { count: 10, every: 0.09, volume: 0.07 });
};

const siegeDark = (live, start) => {
  const runsOut = { from: 1300, to: 90, attack: 0.02, duration: 1.3, volume: 0.14 };
  steam(live, { start, ...runsOut, type: 'lowpass' });
  hum(live, { start, from: 78, to: 27, duration: 1.2, volume: 0.06 });
};

const siegeDies = (live, start) => {
  step(live, start, { deep: 19, volume: 0.27 });
  metal(live, { start: start + 0.04, frequencies: [82, 127, 204], duration: 1, volume: 0.05 });
  step(live, start + 0.17, { deep: 32, volume: 0.1 });
};

export const SIEGE_BRUTE_MOODS = {
  siegeJumps,
  siegeFalls,
  siegeLands,
  siegeSlumps,
  siegeWakes,
  siegeRoars,
  siegeBreaks,
  siegeDark,
  siegeDies,
};

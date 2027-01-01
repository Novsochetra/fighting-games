import { crackle, hum, light, step } from './signal-tyrant-layers.js';
import { crunch, metal, thump } from './layers.js';

// his ship and its masts, what wears him out and how he ends
const tyrantCrown = (live, start) => {
  hum(live, { start, from: 41, to: 62, duration: 1.3, volume: 0.06 });
  light(live, { start, from: 180, to: 760, attack: 0.8, duration: 0.5, volume: 0.12 });
};

const tyrantMast = (live, start) => {
  light(live, { start, from: 600, to: 2400, attack: 0.05, duration: 0.5, volume: 0.1 });
  crackle(live, start, { count: 4, every: 0.06, volume: 0.05 });
};

const tyrantFloods = (live, start) => {
  light(live, { start, from: 260, to: 1400, attack: 0.1, duration: 1.1, volume: 0.17 });
  thump(live, { start, from: 84, to: 36, duration: 0.8, volume: 0.17 });
};

const tyrantMarks = (live, start) => {
  light(live, { start, from: 1100, to: 1500, attack: 0.02, duration: 0.24, volume: 0.07 });
  thump(live, { start, from: 190, to: 150, duration: 0.12, volume: 0.07 });
};

const tyrantFull = (live, start) => {
  hum(live, { start, from: 38, to: 114, duration: 1.9, volume: 0.07 });
  light(live, { start, from: 200, to: 2400, attack: 1.3, duration: 0.6, volume: 0.16 });
  thump(live, { start, from: 88, to: 26, duration: 1, volume: 0.2 });
};

const tyrantVolley = (live, start) => {
  thump(live, { start, from: 150, to: 22, duration: 1.1, volume: 0.27 });
  light(live, { start, from: 3000, to: 420, attack: 0.01, duration: 1, volume: 0.22 });
  crackle(live, start + 0.05, { count: 8, every: 0.06, volume: 0.06 });
};

const tyrantRoar = (live, start) => {
  hum(live, { start, from: 62, to: 97, duration: 1.3, volume: 0.07 });
  light(live, { start, from: 420, to: 1500, attack: 0.3, duration: 0.9, volume: 0.17 });
  crunch(live, { start, duration: 0.9, volume: 0.06, frequency: 500 });
  thump(live, { start, from: 92, to: 28, duration: 0.9, volume: 0.17 });
};

const tyrantSlumps = (live, start) => {
  step(live, start, { deep: 30, volume: 0.13 });
  hum(live, { start, from: 104, to: 33, duration: 0.9, volume: 0.045 });
  light(live, {
    start: start + 0.15,
    from: 2200,
    to: 900,
    attack: 0.1,
    duration: 0.9,
    volume: 0.07,
  });
};

const tyrantWakes = (live, start) => {
  hum(live, { start, from: 36, to: 92, duration: 0.7, volume: 0.045 });
  light(live, { start, from: 300, to: 1200, attack: 0.4, duration: 0.24, volume: 0.09 });
};

const tyrantTips = (live, start) => {
  crunch(live, { start, duration: 0.5, volume: 0.17, frequency: 420 });
  thump(live, { start, from: 82, to: 34, duration: 0.7, volume: 0.17 });
  metal(live, { start: start + 0.1, frequencies: [104, 157], duration: 0.5, volume: 0.03 });
};

const tyrantStops = (live, start) => {
  thump(live, { start, from: 140, to: 26, duration: 0.9, volume: 0.24 });
  hum(live, { start, from: 128, to: 36, duration: 1.8, volume: 0.06 });
  crackle(live, start, { count: 14, every: 0.09, volume: 0.07 });
};

const tyrantDies = (live, start) => {
  step(live, start, { deep: 21, volume: 0.24 });
  metal(live, { start: start + 0.04, frequencies: [87, 133, 211], duration: 1, volume: 0.045 });
  step(live, start + 0.19, { deep: 34, volume: 0.09 });
};

// the last of the light runs down and nothing comes after it
const tyrantSilent = (live, start) => {
  light(live, {
    start,
    from: 1600,
    to: 90,
    attack: 0.02,
    duration: 1.4,
    volume: 0.14,
    type: 'lowpass',
  });
  hum(live, { start, from: 74, to: 28, duration: 1.3, volume: 0.05 });
};

const tyrantFreed = (live, start) => {
  metal(live, { start, frequencies: [196, 294, 392], duration: 1.7, volume: 0.03 });
  light(live, { start, from: 700, to: 300, attack: 0.05, duration: 0.9, volume: 0.04 });
};

export const SIGNAL_TYRANT_MOODS = {
  tyrantCrown,
  tyrantMast,
  tyrantFloods,
  tyrantMarks,
  tyrantFull,
  tyrantVolley,
  tyrantRoar,
  tyrantSlumps,
  tyrantWakes,
  tyrantTips,
  tyrantStops,
  tyrantDies,
  tyrantSilent,
  tyrantFreed,
};

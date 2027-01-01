import { crackle, hum, light, step } from './signal-tyrant-layers.js';
import { SIGNAL_TYRANT_MOODS } from './signal-tyrant-moods.js';
import { crunch, metal, thump } from './layers.js';

const tyrantStep = (live, start) => {
  step(live, start, { deep: 40, volume: 0.07 });
};

const tyrantCoil = (live, start) => {
  hum(live, { start, from: 46, to: 138, duration: 0.7, volume: 0.04 });
  light(live, { start, from: 320, to: 1900, attack: 0.55, duration: 0.14, volume: 0.13 });
  crackle(live, start + 0.3, { count: 5, every: 0.08, volume: 0.04 });
};

const tyrantFires = (live, start) => {
  thump(live, { start, from: 210, to: 34, duration: 0.5, volume: 0.24 });
  light(live, { start, from: 2400, to: 260, attack: 0.005, duration: 0.5, volume: 0.22 });
  crackle(live, start + 0.02, { count: 4, every: 0.04, volume: 0.08 });
};

const tyrantBursts = (live, start) => {
  thump(live, { start, from: 150, to: 40, duration: 0.3, volume: 0.15 });
  light(live, { start, from: 1900, to: 420, attack: 0.005, duration: 0.3, volume: 0.13 });
  crackle(live, start + 0.04, { count: 6, every: 0.05, volume: 0.05 });
};

const tyrantClaw = (live, start) => {
  hum(live, { start, from: 52, to: 76, duration: 0.5, volume: 0.03 });
  light(live, { start, from: 240, to: 620, attack: 0.3, duration: 0.2, volume: 0.08 });
};

const tyrantRakes = (live, start) => {
  light(live, { start, from: 1500, to: 300, attack: 0.01, duration: 0.26, volume: 0.2 });
  step(live, start + 0.03, { deep: 34, volume: 0.12 });
  crunch(live, { start: start + 0.03, duration: 0.3, volume: 0.1, frequency: 1300 });
};

const tyrantLeaps = (live, start) => {
  thump(live, { start, from: 96, to: 46, duration: 0.5, volume: 0.17 });
  light(live, { start, from: 260, to: 1500, attack: 0.1, duration: 0.6, volume: 0.2 });
};

const tyrantFalls = (live, start) => {
  light(live, { start, from: 1700, to: 240, attack: 0.3, duration: 0.14, volume: 0.17 });
};

const tyrantLands = (live, start) => {
  step(live, start, { deep: 24, volume: 0.2 });
  thump(live, { start, from: 74, to: 24, duration: 1, volume: 0.2 });
  light(live, { start, from: 900, to: 180, attack: 0.01, duration: 0.7, volume: 0.14 });
  crackle(live, start + 0.1, { count: 6, every: 0.07, volume: 0.05 });
};

// his call into the sky: three short words, each higher
const tyrantSignal = (live, start) => {
  [0, 0.14, 0.28].forEach((later, i) => {
    const at = start + later;
    hum(live, { start: at, from: 88 + i * 34, to: 92 + i * 34, duration: 0.16, volume: 0.05 });
    light(live, { start: at, from: 900, to: 1500, attack: 0.02, duration: 0.1, volume: 0.09 });
  });
};

const tyrantColumn = (live, start) => {
  light(live, { start, from: 300, to: 2200, attack: 0.4, duration: 1, volume: 0.16 });
  hum(live, { start, from: 58, to: 61, duration: 1.5, volume: 0.04 });
};

const tyrantColumnHits = (live, start) => {
  thump(live, { start, from: 130, to: 32, duration: 0.5, volume: 0.17 });
  light(live, { start, from: 2600, to: 700, attack: 0.005, duration: 0.42, volume: 0.15 });
};

const tyrantThreads = (live, start) => {
  light(live, { start, from: 700, to: 2300, attack: 0.16, duration: 0.3, volume: 0.1 });
  crackle(live, start, { count: 8, every: 0.06, volume: 0.03 });
};

const tyrantJoins = (live, start) => {
  metal(live, { start, frequencies: [165, 247, 331], duration: 0.9, volume: 0.035 });
  hum(live, { start, from: 82, to: 83, duration: 1.1, volume: 0.035 });
};

const tyrantRing = (live, start) => {
  thump(live, { start, from: 110, to: 38, duration: 0.45, volume: 0.17 });
  light(live, { start, from: 380, to: 1300, attack: 0.01, duration: 0.5, volume: 0.14 });
};

const tyrantSnaps = (live, start) => {
  metal(live, { start, frequencies: [392, 587, 831], duration: 0.7, volume: 0.06 });
  thump(live, { start, from: 320, to: 48, duration: 0.3, volume: 0.22 });
  crackle(live, start, { count: 10, every: 0.045, volume: 0.1 });
};

export const SIGNAL_TYRANT_SOUNDS = {
  tyrantStep,
  tyrantCoil,
  tyrantFires,
  tyrantBursts,
  tyrantClaw,
  tyrantRakes,
  tyrantLeaps,
  tyrantFalls,
  tyrantLands,
  tyrantSignal,
  tyrantColumn,
  tyrantColumnHits,
  tyrantThreads,
  tyrantJoins,
  tyrantRing,
  tyrantSnaps,
  ...SIGNAL_TYRANT_MOODS,
};

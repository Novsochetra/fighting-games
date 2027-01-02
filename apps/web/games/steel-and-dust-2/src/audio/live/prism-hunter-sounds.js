import { crunch, thump } from './layers.js';
import { air, clink, foot } from './prism-hunter-layers.js';
import { PRISM_HUNTER_LIGHT_SOUNDS } from './prism-hunter-light-sounds.js';
import { PRISM_HUNTER_MOODS } from './prism-hunter-moods.js';

const hunterStep = (live, start) => {
  foot(live, start, { deep: 78, volume: 0.08 });
};

const hunterHops = (live, start) => {
  foot(live, start, { deep: 90, volume: 0.09 });
  air(live, { start, from: 700, to: 1500, attack: 0.08, duration: 0.2, volume: 0.1 });
};

const hunterDraws = (live, start) => {
  clink(live, { start, pitch: 560, duration: 0.14, volume: 0.07 });
  air(live, { start, from: 900, to: 2200, attack: 0.34, duration: 0.08, volume: 0.08 });
};

const hunterThrusts = (live, start) => {
  air(live, { start, from: 3600, to: 800, attack: 0.005, duration: 0.2, volume: 0.24 });
  thump(live, { start, from: 210, to: 64, duration: 0.18, volume: 0.17 });
  clink(live, { start: start + 0.03, pitch: 1180, duration: 0.12, volume: 0.07 });
};

const hunterLeaps = (live, start) => {
  foot(live, start, { deep: 58, volume: 0.15 });
  air(live, { start, from: 500, to: 2600, attack: 0.1, duration: 0.4, volume: 0.16 });
};

const hunterFalls = (live, start) => {
  air(live, { start, from: 3000, to: 700, attack: 0.1, duration: 0.08, volume: 0.2 });
};

const hunterLands = (live, start) => {
  thump(live, { start, from: 170, to: 36, duration: 0.5, volume: 0.26 });
  crunch(live, { start, duration: 0.34, volume: 0.17, frequency: 760 });
  clink(live, { start: start + 0.02, pitch: 690, duration: 0.2, volume: 0.07 });
};

const hunterCalls = (live, start) => {
  [0, 0.09, 0.18].forEach((later, i) => {
    clink(live, { start: start + later, pitch: 880 + i * 220, duration: 0.15, volume: 0.06 });
  });
};

const hunterSweeps = (live, start) => {
  air(live, { start, from: 1800, to: 600, attack: 0.03, duration: 0.24, volume: 0.17 });
};

export const PRISM_HUNTER_SOUNDS = {
  hunterStep,
  hunterHops,
  hunterDraws,
  hunterThrusts,
  hunterLeaps,
  hunterFalls,
  hunterLands,
  hunterCalls,
  hunterSweeps,
  ...PRISM_HUNTER_LIGHT_SOUNDS,
  ...PRISM_HUNTER_MOODS,
};

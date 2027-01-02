import { click, crunch, metal, thump } from './layers.js';
import { SIEGE_BRUTE_MOODS } from './siege-brute-moods.js';
import { hum, light as steam, step } from './machine-layers.js';

const siegeStep = (live, start) => {
  step(live, start, { deep: 34, volume: 0.1 });
};

const siegeLifts = (live, start) => {
  hum(live, { start, from: 44, to: 88, duration: 0.6, volume: 0.04 });
  steam(live, { start, from: 420, to: 1100, attack: 0.3, duration: 0.3, volume: 0.1 });
};

const siegeHits = (live, start) => {
  step(live, start, { deep: 24, volume: 0.22 });
  crunch(live, { start: start + 0.02, duration: 0.5, volume: 0.16, frequency: 620 });
  metal(live, { start, frequencies: [92, 146], duration: 0.5, volume: 0.03 });
};

const siegeSpins = (live, start) => {
  for (let i = 0; i < 9; i++) {
    const at = start + 0.52 * Math.sqrt(i / 9);
    click(live, { start: at, volume: 0.05 + i * 0.006, frequency: 900 + i * 90 });
  }

  hum(live, { start, from: 52, to: 124, duration: 0.6, volume: 0.03 });
};

const siegeShoots = (live, start) => {
  thump(live, { start, from: 240, to: 44, duration: 0.2, volume: 0.2 });
  steam(live, { start, from: 2100, to: 700, attack: 0.004, duration: 0.16, volume: 0.17 });
  click(live, { start, volume: 0.09, frequency: 2200 });
};

const siegeChips = (live, start) => {
  crunch(live, { start, duration: 0.14, volume: 0.08, frequency: 1500 });
};

const siegeRuns = (live, start) => {
  steam(live, { start, from: 260, to: 1700, attack: 0.5, duration: 0.3, volume: 0.17 });
  hum(live, { start, from: 40, to: 84, duration: 0.9, volume: 0.05 });
};

const siegeStops = (live, start) => {
  step(live, start, { deep: 26, volume: 0.18 });
  crunch(live, { start, duration: 0.4, volume: 0.14, frequency: 820 });
  steam(live, {
    start: start + 0.1,
    from: 1500,
    to: 500,
    attack: 0.02,
    duration: 0.7,
    volume: 0.1,
  });
};

const siegeTips = (live, start) => {
  metal(live, { start, frequencies: [131, 197], duration: 0.34, volume: 0.04 });
  click(live, { start: start + 0.06, volume: 0.1, frequency: 1200 });
};

const siegeLobs = (live, start) => {
  thump(live, { start, from: 170, to: 62, duration: 0.24, volume: 0.17 });
  steam(live, { start, from: 900, to: 2200, attack: 0.01, duration: 0.24, volume: 0.1 });
};

const siegeBursts = (live, start) => {
  thump(live, { start, from: 130, to: 28, duration: 0.6, volume: 0.24 });
  steam(live, { start, from: 1800, to: 240, attack: 0.005, duration: 0.6, volume: 0.17 });
  crunch(live, { start: start + 0.03, duration: 0.34, volume: 0.1, frequency: 900 });
};

export const SIEGE_BRUTE_SOUNDS = {
  siegeStep,
  siegeLifts,
  siegeHits,
  siegeSpins,
  siegeShoots,
  siegeChips,
  siegeRuns,
  siegeStops,
  siegeTips,
  siegeLobs,
  siegeBursts,
  ...SIEGE_BRUTE_MOODS,
};

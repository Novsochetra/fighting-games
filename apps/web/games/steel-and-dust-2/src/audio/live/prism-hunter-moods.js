import { crunch, thump } from './layers.js';
import { air, clink, foot, ray, splinters } from './prism-hunter-layers.js';

const hunterLamp = (live, start) => {
  clink(live, { start, pitch: 820, duration: 0.22, volume: 0.05 });
  air(live, { start, from: 500, to: 900, attack: 0.05, duration: 0.3, volume: 0.06 });
};

const hunterFeeds = (live, start) => {
  ray(live, { start, from: 240, to: 720, swell: 0.45, duration: 0.25, volume: 0.05 });
};

const hunterEyes = (live, start) => {
  [0, 0.07, 0.14].forEach((later, i) => {
    clink(live, { start: start + later, pitch: 1150 + i * 240, duration: 0.12, volume: 0.06 });
  });
  crunch(live, { start, duration: 0.3, volume: 0.07, frequency: 700 });
};

const hunterStands = (live, start) => {
  crunch(live, { start, duration: 0.5, volume: 0.14, frequency: 620 });
  foot(live, start + 0.12, { deep: 52, volume: 0.16 });
  foot(live, start + 0.34, { deep: 44, volume: 0.18 });
  splinters(live, start + 0.1, { count: 5, every: 0.08, pitch: 1300, volume: 0.03 });
};

const hunterMirrorRises = (live, start) => {
  crunch(live, { start, duration: 0.2, volume: 0.09, frequency: 900 });
  ray(live, { start, from: 520, to: 1040, swell: 0.16, duration: 0.24, volume: 0.05 });
};

const hunterCries = (live, start) => {
  ray(live, { start, from: 980, to: 1470, swell: 0.12, duration: 0.6, volume: 0.06 });
  ray(live, { start: start + 0.05, from: 1310, to: 1120, swell: 0.1, duration: 0.5, volume: 0.05 });
  crunch(live, { start, duration: 0.5, volume: 0.05, frequency: 1700 });
};

const hunterKneels = (live, start) => {
  foot(live, start, { deep: 46, volume: 0.18 });
  clink(live, { start: start + 0.03, pitch: 640, duration: 0.24, volume: 0.07 });
  ray(live, { start: start + 0.08, from: 620, to: 310, swell: 0.05, duration: 0.6, volume: 0.04 });
};

const hunterWakes = (live, start) => {
  ray(live, { start, from: 310, to: 830, swell: 0.3, duration: 0.14, volume: 0.05 });
  foot(live, start + 0.3, { deep: 60, volume: 0.1 });
};

const hunterStops = (live, start) => {
  ray(live, { start, from: 1480, to: 240, swell: 0.02, duration: 0.9, volume: 0.07 });
  splinters(live, start, { count: 8, every: 0.06, pitch: 1500, volume: 0.06 });
  thump(live, { start, from: 180, to: 48, duration: 0.5, volume: 0.18 });
};

const hunterDies = (live, start) => {
  thump(live, { start, from: 120, to: 30, duration: 0.8, volume: 0.24 });
  crunch(live, { start, duration: 0.6, volume: 0.17, frequency: 520 });
  foot(live, start + 0.16, { deep: 40, volume: 0.12 });
};

const hunterPlate = (live, start) => {
  crunch(live, { start, duration: 0.16, volume: 0.12, frequency: 1000 });
  clink(live, { start: start + 0.02, pitch: 460, duration: 0.14, volume: 0.07 });
  clink(live, { start: start + 0.2, pitch: 520, duration: 0.1, volume: 0.04 });
};

const hunterShipDark = (live, start) => {
  [0, 0.2, 0.4, 0.6].forEach((later, i) => {
    clink(live, { start: start + later, pitch: 820 - i * 130, duration: 0.2, volume: 0.05 });
  });
  ray(live, { start, from: 520, to: 130, swell: 0.1, duration: 1.2, volume: 0.04 });
};

export const PRISM_HUNTER_MOODS = {
  hunterLamp,
  hunterFeeds,
  hunterEyes,
  hunterStands,
  hunterMirrorRises,
  hunterCries,
  hunterKneels,
  hunterWakes,
  hunterStops,
  hunterDies,
  hunterPlate,
  hunterShipDark,
};

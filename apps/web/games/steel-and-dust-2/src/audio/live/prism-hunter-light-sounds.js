import { thump } from './layers.js';
import { air, clink, ray, splinters } from './prism-hunter-layers.js';

const hunterOpens = (live, start) => {
  [0, 0.05, 0.1].forEach((later, i) => {
    clink(live, { start: start + later, pitch: 700 + i * 190, duration: 0.08, volume: 0.07 });
  });
};

const hunterAims = (live, start) => {
  ray(live, { start, from: 760, to: 1520, swell: 0.5, duration: 0.12, volume: 0.05 });
};

const hunterMirrors = (live, start) => {
  [0, 0.06, 0.12].forEach((later, i) => {
    air(live, {
      ...{ start: start + later, from: 1400 + i * 300, to: 2600, attack: 0.04 },
      ...{ duration: 0.14, volume: 0.08 },
    });
  });
};

const hunterBeams = (live, start) => {
  ray(live, { start, from: 1900, to: 1240, swell: 0.005, duration: 0.36, volume: 0.08 });
  thump(live, { start, from: 260, to: 70, duration: 0.24, volume: 0.17 });
  air(live, { start, from: 5200, to: 1800, attack: 0.005, duration: 0.3, volume: 0.17 });
};

const hunterFires = (live, start) => {
  hunterBeams(live, start);
  [0.03, 0.07, 0.11].forEach((later, i) => {
    clink(live, { start: start + later, pitch: 1240 + i * 330, duration: 0.14, volume: 0.08 });
  });
};

const hunterMirrorCracks = (live, start) => {
  clink(live, { start, pitch: 1680, duration: 0.1, volume: 0.12 });
  splinters(live, start + 0.02, { count: 5, every: 0.035, pitch: 2100, volume: 0.07 });
};

const hunterMirrorBreaks = (live, start) => {
  thump(live, { start, from: 240, to: 90, duration: 0.12, volume: 0.1 });
  splinters(live, start, { count: 11, every: 0.04, pitch: 1500, volume: 0.1 });
};

const hunterTurnedBack = (live, start) => {
  ray(live, { start, from: 1240, to: 2100, swell: 0.005, duration: 0.3, volume: 0.08 });
  thump(live, { start: start + 0.06, from: 300, to: 52, duration: 0.3, volume: 0.22 });
};

const hunterDartFalls = (live, start) => {
  ray(live, { start, from: 2300, to: 1300, swell: 0.01, duration: 0.17, volume: 0.03 });
};

const hunterDartLands = (live, start) => {
  thump(live, { start, from: 220, to: 80, duration: 0.1, volume: 0.11 });
  clink(live, { start, pitch: 1420, duration: 0.1, volume: 0.06 });
};

const hunterDartBreaks = (live, start) => {
  splinters(live, start, { count: 5, every: 0.03, pitch: 1900, volume: 0.08 });
};

const hunterCageMarks = (live, start) => {
  ray(live, { start, from: 540, to: 1080, swell: 0.7, duration: 0.2, volume: 0.05 });
  clink(live, { start, pitch: 930, duration: 0.12, volume: 0.05 });
};

const hunterCage = (live, start) => {
  thump(live, { start, from: 200, to: 46, duration: 0.5, volume: 0.24 });
  [1, 1.33, 1.5].forEach((share) => {
    ray(live, {
      ...{ start, from: 1240 * share, to: 1180 * share, swell: 0.005 },
      ...{ duration: 0.4, volume: 0.05 },
    });
  });
  air(live, { start, from: 6000, to: 2200, attack: 0.005, duration: 0.36, volume: 0.18 });
};

const hunterDusk = (live, start) => {
  ray(live, { start, from: 660, to: 220, swell: 0.3, duration: 0.9, volume: 0.05 });
};

export const PRISM_HUNTER_LIGHT_SOUNDS = {
  hunterOpens,
  hunterAims,
  hunterMirrors,
  hunterBeams,
  hunterFires,
  hunterMirrorCracks,
  hunterMirrorBreaks,
  hunterTurnedBack,
  hunterDartFalls,
  hunterDartLands,
  hunterDartBreaks,
  hunterCageMarks,
  hunterCage,
  hunterDusk,
};

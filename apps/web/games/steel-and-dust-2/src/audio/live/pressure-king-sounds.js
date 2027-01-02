import { groan } from './groan.js';
import { click, crunch, metal, thump } from './layers.js';
import { PRESSURE_KING_MOODS } from './pressure-king-moods.js';
import { air, clatter, servo, stomp, valve } from './pressure-king-layers.js';

const kingServo = (live, start) =>
  servo(live, start, { from: 84, to: 132, duration: 0.24, volume: 0.03 });

const kingStep = (live, start) => {
  stomp(live, start, { deep: 38, volume: 0.13 });
  valve(live, start + 0.05, { duration: 0.12, volume: 0.025 });
};

const kingAims = (live, start) => {
  servo(live, start, { from: 70, to: 150, duration: 0.5, volume: 0.035 });
  clatter(live, start + 0.34, { count: 3, every: 0.07, volume: 0.03 });
};

const kingFires = (live, start) => {
  thump(live, { start, from: 190, to: 42, duration: 0.3, volume: 0.2 });
  crunch(live, { start, duration: 0.1, volume: 0.12, frequency: 1100 });
  valve(live, start, { duration: 0.3, volume: 0.07 });
};

const kingSticks = (live, start) => {
  thump(live, { start, from: 260, to: 90, duration: 0.12, volume: 0.14 });
  metal(live, { start, frequencies: [340, 523, 811], duration: 0.34, volume: 0.05 });
  crunch(live, { start, duration: 0.1, volume: 0.09, frequency: 700 });
};

const kingReels = (live, start) => {
  click(live, { start, volume: 0.05, frequency: 1900 });
  metal(live, { start, frequencies: [410, 640], duration: 0.06, volume: 0.02 });
};

const kingLifts = (live, start) =>
  servo(live, start, { from: 58, to: 124, duration: 0.55, volume: 0.045 });

const kingFalls = (live, start) =>
  air(live, { start, from: 340, to: 1300, attack: 0.07, duration: 0.08, volume: 0.2 });

const kingSlams = (live, start) => {
  stomp(live, start, { deep: 26, volume: 0.2 });
  crunch(live, { start: start + 0.03, duration: 0.3, volume: 0.1, frequency: 380 });
  air(live, { start, from: 700, to: 1500, attack: 0.05, duration: 0.6, volume: 0.1 });
};

const kingSpins = (live, start) => {
  groan(live, { start, from: 62, to: 236, duration: 1.1, volume: 0.05 });
  groan(live, { start, from: 93, to: 351, duration: 1.1, volume: 0.022 });
  air(live, { start, from: 700, to: 2600, attack: 0.7, duration: 0.4, volume: 0.07 });
};

const kingBounds = (live, start) => {
  stomp(live, start, { deep: 34, volume: 0.15 });
  groan(live, { start, from: 236, to: 222, duration: 0.24, volume: 0.045 });
};

const kingDrives = (live, start) => {
  stomp(live, start, { deep: 24, volume: 0.21 });
  groan(live, { start, from: 222, to: 46, duration: 0.7, volume: 0.07 });
  crunch(live, { start, duration: 0.34, volume: 0.14, frequency: 860 });
  clatter(live, start + 0.16, { count: 5, every: 0.08, volume: 0.035 });
};

const kingTugs = (live, start) => {
  groan(live, { start, from: 96, to: 74, duration: 0.2, volume: 0.04 });
  crunch(live, { start, duration: 0.07, volume: 0.05, frequency: 480 });
};

const kingOpens = (live, start) => {
  metal(live, { start, frequencies: [196, 297, 431], duration: 0.5, volume: 0.06 });
  valve(live, start, { duration: 0.5, volume: 0.08 });
};

const kingShuts = (live, start) => {
  thump(live, { start, from: 170, to: 64, duration: 0.16, volume: 0.14 });
  metal(live, { start, frequencies: [228, 342], duration: 0.3, volume: 0.06 });
  clatter(live, start + 0.1, { count: 3, every: 0.06, volume: 0.03 });
};

const kingHatch = (live, start) => {
  servo(live, start, { from: 130, to: 190, duration: 0.16, volume: 0.03 });
  metal(live, { start: start + 0.12, frequencies: [312, 470], duration: 0.2, volume: 0.05 });
};

const kingLobs = (live, start) => {
  thump(live, { start, from: 210, to: 66, duration: 0.2, volume: 0.15 });
  valve(live, start, { duration: 0.16, volume: 0.05 });
};

const kingBombLands = (live, start) => {
  thump(live, { start, from: 180, to: 92, duration: 0.1, volume: 0.1 });
  metal(live, { start, frequencies: [268, 409], duration: 0.3, volume: 0.05 });
};

const kingBursts = (live, start) => {
  thump(live, { start, from: 150, to: 30, duration: 0.5, volume: 0.22 });
  crunch(live, { start, duration: 0.26, volume: 0.15, frequency: 640 });
  air(live, { start, from: 2200, to: 190, attack: 0.005, duration: 0.5, volume: 0.13 });
};

const kingSentBack = (live, start) => {
  metal(live, { start, frequencies: [392, 611, 947], duration: 0.5, volume: 0.1 });
  thump(live, { start, from: 320, to: 120, duration: 0.14, volume: 0.15 });
  air(live, { start, from: 600, to: 1800, attack: 0.1, duration: 0.3, volume: 0.1 });
};

const kingHome = (live, start) => {
  kingBursts(live, start);
  metal(live, { start, frequencies: [131, 207, 318], duration: 0.9, volume: 0.1 });
  clatter(live, start + 0.2, { count: 6, every: 0.07, volume: 0.035 });
};

const kingSwells = (live, start) => {
  groan(live, { start, from: 52, to: 94, duration: 1, volume: 0.05 });
  air(live, { start, from: 1200, to: 4200, attack: 0.7, duration: 0.3, volume: 0.09 });
};

const kingJoint = (live, start) => {
  thump(live, { start, from: 130, to: 48, duration: 0.2, volume: 0.13 });
  valve(live, start, { duration: 0.42, volume: 0.13 });
};

export const PRESSURE_KING_SOUNDS = {
  ...{ kingServo, kingStep, kingAims, kingFires, kingSticks, kingReels, kingLifts, kingFalls },
  ...{ kingSlams, kingSpins, kingBounds, kingDrives, kingTugs, kingOpens, kingShuts, kingHatch },
  ...{ kingLobs, kingBombLands, kingBursts, kingSentBack, kingHome, kingSwells, kingJoint },
  ...PRESSURE_KING_MOODS,
};

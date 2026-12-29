import { air, blow, knocks } from './gravity-warden-layers.js';
import { click, crunch, metal, thump } from './layers.js';
import { groan } from './groan.js';

// what he does to the weight of things, how he burns out and how he ends
const wardenOpens = (live, start) => {
  knocks(live, start, { count: 3, every: 0.07, volume: 0.05 });
  groan(live, { start, from: 66, to: 92, duration: 0.5, volume: 0.045 });
  air(live, { start, from: 900, to: 260, attack: 0.05, duration: 0.5, volume: 0.13 });
};

const wardenPull = (live, start) => {
  air(live, { start, from: 520, to: 150, attack: 0.3, duration: 0.55, volume: 0.15 });
  groan(live, { start, from: 61, to: 52, duration: 0.85, volume: 0.035 });
};

const wardenBlink = (live, start) => {
  thump(live, { start, from: 96, to: 78, duration: 0.13, volume: 0.14 });
  click(live, { start, volume: 0.03, frequency: 1200 });
};

const wardenRing = (live, start) => {
  blow(live, start, { deep: 28, volume: 0.17 });
  air(live, { start, from: 260, to: 1300, attack: 0.02, duration: 0.6, volume: 0.17 });
};

// the floor lets go: everything sinks away upward
const wardenZero = (live, start) => {
  groan(live, { start, from: 82, to: 31, duration: 1.8, volume: 0.07 });
  air(live, { start, from: 900, to: 110, attack: 0.1, duration: 1.7, volume: 0.17 });
  thump(live, { start, from: 70, to: 24, duration: 1.1, volume: 0.16 });
};

const wardenWeight = (live, start) => {
  air(live, { start, from: 130, to: 520, attack: 0.05, duration: 0.3, volume: 0.17 });
  blow(live, start + 0.05, { deep: 22, volume: 0.17 });
};

const wardenStone = (live, start) => {
  thump(live, { start, from: 180, to: 62, duration: 0.15, volume: 0.08 });
  crunch(live, { start, duration: 0.1, volume: 0.05, frequency: 900 });
};

const wardenSinks = (live, start) => {
  blow(live, start, { deep: 34, volume: 0.13 });
  groan(live, { start, from: 90, to: 29, duration: 1.2, volume: 0.05 });
};

const wardenWakes = (live, start) => {
  groan(live, { start, from: 33, to: 70, duration: 0.8, volume: 0.05 });
  air(live, { start, from: 140, to: 380, attack: 0.5, duration: 0.3, volume: 0.1 });
};

const wardenStops = (live, start) => {
  blow(live, start, { deep: 24, volume: 0.17 });
  groan(live, { start: start + 0.1, from: 104, to: 34, duration: 1.7, volume: 0.06 });
};

const wardenFalls = (live, start) => {
  blow(live, start, { deep: 21, volume: 0.2 });
  knocks(live, start + 0.2, { count: 8, every: 0.11, volume: 0.035 });
};

const wardenLastLight = (live, start) => {
  thump(live, { start, from: 110, to: 86, duration: 0.3, volume: 0.07 });
  air(live, { start, from: 300, to: 620, attack: 0.6, duration: 1, volume: 0.06 });
};

const wardenStar = (live, start) => {
  metal(live, { start, frequencies: [196, 294, 392], duration: 1.6, volume: 0.03 });
  air(live, { start, from: 800, to: 300, attack: 0.02, duration: 0.8, volume: 0.05 });
};

export const GRAVITY_WARDEN_MOODS = {
  wardenOpens,
  wardenPull,
  wardenBlink,
  wardenRing,
  wardenZero,
  wardenWeight,
  wardenStone,
  wardenSinks,
  wardenWakes,
  wardenStops,
  wardenFalls,
  wardenLastLight,
  wardenStar,
};

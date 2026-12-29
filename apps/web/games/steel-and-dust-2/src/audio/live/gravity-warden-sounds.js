import { GRAVITY_WARDEN_MOODS } from './gravity-warden-moods.js';
import { air, blow, knocks } from './gravity-warden-layers.js';
import { click, metal, thump } from './layers.js';
import { groan } from './groan.js';

const wardenRumble = (live, start) => {
  thump(live, { start, from: 52, to: 30, duration: 0.9, volume: 0.15 });
  air(live, {
    start,
    from: 120,
    to: 210,
    attack: 0.3,
    duration: 0.8,
    volume: 0.14,
    type: 'lowpass',
  });
  knocks(live, start + 0.15, { count: 4, every: 0.17, volume: 0.03 });
};

const wardenPiece = (live, start) => {
  thump(live, { start, from: 190, to: 84, duration: 0.14, volume: 0.07 });
  metal(live, { start, frequencies: [176, 262], duration: 0.4, volume: 0.02 });
  click(live, { start, volume: 0.03, frequency: 1500 });
};

const wardenEye = (live, start) => {
  thump(live, { start, from: 74, to: 62, duration: 0.24, volume: 0.09 });
  air(live, { start, from: 420, to: 700, attack: 0.04, duration: 0.22, volume: 0.07 });
};

const wardenRoar = (live, start) => {
  groan(live, { start, from: 58, to: 84, duration: 1.3, volume: 0.07 });
  groan(live, { start: start + 0.05, from: 87, to: 63, duration: 1.2, volume: 0.045 });
  air(live, { start, from: 260, to: 900, attack: 0.35, duration: 0.9, volume: 0.17 });
  thump(live, { start, from: 90, to: 28, duration: 0.8, volume: 0.14 });
};

const wardenLift = (live, start) => {
  groan(live, { start, from: 44, to: 71, duration: 0.6, volume: 0.05 });
  air(live, { start, from: 160, to: 420, attack: 0.4, duration: 0.2, volume: 0.1 });
};

const wardenSlam = (live, start) => {
  blow(live, start, { deep: 30, volume: 0.17 });
  knocks(live, start + 0.12, { count: 4, every: 0.08, volume: 0.035 });
};

const wardenTwinSlam = (live, start) => {
  blow(live, start, { deep: 25, volume: 0.19 });
  blow(live, start + 0.035, { deep: 32, volume: 0.1 });
  knocks(live, start + 0.14, { count: 7, every: 0.07, volume: 0.04 });
};

const wardenSweep = (live, start) => {
  air(live, { start, from: 190, to: 760, attack: 0.14, duration: 0.34, volume: 0.26 });
  groan(live, { start, from: 96, to: 48, duration: 0.5, volume: 0.05 });
};

const wardenCharge = (live, start) => {
  groan(live, { start, from: 48, to: 98, duration: 0.8, volume: 0.045 });
  air(live, { start, from: 240, to: 1100, attack: 0.65, duration: 0.15, volume: 0.13 });
};

const wardenThrow = (live, start) => {
  thump(live, { start, from: 150, to: 52, duration: 0.34, volume: 0.13 });
  air(live, { start, from: 700, to: 260, attack: 0.03, duration: 0.6, volume: 0.15 });
};

const wardenBurst = (live, start) => {
  blow(live, start, { deep: 34, volume: 0.15 });
  air(live, { start, from: 1500, to: 220, attack: 0.02, duration: 0.7, volume: 0.17 });
};

const wardenSpark = (live, start) => {
  thump(live, { start, from: 170, to: 62, duration: 0.2, volume: 0.09 });
  air(live, { start, from: 1200, to: 380, attack: 0.01, duration: 0.24, volume: 0.09 });
};

const wardenSentBack = (live, start) => {
  thump(live, { start, from: 260, to: 70, duration: 0.24, volume: 0.17 });
  metal(live, { start, frequencies: [196, 294, 415], duration: 0.8, volume: 0.045 });
  air(live, { start, from: 340, to: 1700, attack: 0.2, duration: 0.18, volume: 0.18 });
};

const wardenHome = (live, start) => {
  blow(live, start, { deep: 24, volume: 0.21 });
  metal(live, { start, frequencies: [131, 196, 277, 370], duration: 1.1, volume: 0.05 });
  groan(live, { start: start + 0.1, from: 120, to: 40, duration: 1, volume: 0.06 });
};

export const GRAVITY_WARDEN_SOUNDS = {
  wardenRumble,
  wardenPiece,
  wardenEye,
  wardenRoar,
  wardenLift,
  wardenSlam,
  wardenTwinSlam,
  wardenSweep,
  wardenCharge,
  wardenThrow,
  wardenBurst,
  wardenSpark,
  wardenSentBack,
  wardenHome,
  ...GRAVITY_WARDEN_MOODS,
};

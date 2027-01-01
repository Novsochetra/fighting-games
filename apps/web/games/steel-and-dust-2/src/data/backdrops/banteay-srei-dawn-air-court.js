import {
  egretString,
  EGRET_BEAT,
  poses,
  swallow,
  SWALLOW_BEAT,
} from './banteay-srei-dawn-birds.js';

// the raiders' machine wakes the stone keeper: its cold light comes up in his eyes and cracks as the
// heroes come near him, and breathes
const LION_LIGHT = poses('court-lion-light', [0, 1, 2, 3, 3, 2, 1]);
const LION = {
  frames: LION_LIGHT,
  x: 1377,
  foot: 160,
  period: 11,
  comesOn: [1030, 1150],
};

const RUNS = [2, 2, 3, 3];
const cat = (x, foot, extra = {}) => ({
  x,
  foot,
  frames: poses('court-cat', [0, 0, 0, 1, 0, 1, 1, 0, 0, 1]),
  period: 28,
  flees: { near: 44, frames: poses('court-cat', RUNS), period: 4, vx: 1.9, vy: 0, ticks: 70 },
  ...extra,
});

const squirrel = (x, foot, extra = {}) => ({
  x,
  foot,
  frames: poses('court-squirrel', [0, 0, 1, 0, 0, 0, 1, 1]),
  period: 23,
  flees: { near: 40, frames: poses('court-squirrel', RUNS), period: 3, vx: 1.7, vy: 0, ticks: 60 },
  ...extra,
});

const bird = (name, x, foot, { vx = 1.7, ...extra } = {}) => ({
  x,
  foot,
  frames: poses(`court-${name}`, [0, 0, 1, 0, 1, 1, 0, 0]),
  period: 19,
  flees: { near: 48, frames: poses(`court-${name}`, [2, 3]), period: 5, vx, vy: 1.5, ticks: 130 },
  ...extra,
});

const ANIMALS = [
  squirrel(216, 96),
  cat(304, 160, { faces: 'left' }),
  bird('myna', 556, 152),
  bird('myna', 926, 144, { faces: 'left', phase: 61, vx: 1.4 }),
  squirrel(1004, 144, { phase: 40 }),
  bird('dove', 1226, 152, { phase: 12 }),
  bird('dove', 1250, 152, { faces: 'left', phase: 77, vx: 1.4 }),
  bird('dove', 1270, 152, { phase: 105, vx: 1.9 }),
];

export const COURT_AIR = [
  {
    kind: 'bcFlight',
    plane: 'back',
    parallax: 0.6,
    birds: [
      ...egretString({ from: [-80, 60], to: [900, 18], start: 700 }),
      swallow([-320, 60], [1000, 34], 380),
      swallow([1100, 44], [-320, 76], 60),
    ],
  },
  { kind: 'bcPerch', plane: 'road', perches: ANIMALS },
  { kind: 'loops', plane: 'road', loops: [LION] },
  { kind: 'smoke', plane: 'road', emitters: [{ x: 1098, y: 151 }], drift: 1 },
  { kind: 'leaves', plane: 'back', count: 7, drift: 1, wind: 0.22, shapes: 'leaves' },
  { kind: 'motes', plane: 'front', count: 16, drift: 0.9, top: 50, bottom: 178 },
];

const POSED = ['cat', 'myna', 'dove', 'squirrel'];

export const COURT_FX = [
  ...new Set(LION_LIGHT),
  ...POSED.flatMap((name) => poses(`court-${name}`, [0, 1, 2, 3])),
  ...EGRET_BEAT,
  ...SWALLOW_BEAT,
];

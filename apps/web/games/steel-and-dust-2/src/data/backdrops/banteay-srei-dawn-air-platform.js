import {
  egretString,
  EGRET_BEAT,
  poses,
  swallow,
  SWALLOW_BEAT,
} from './banteay-srei-dawn-birds.js';

const CROWN_LIGHT = poses('plat-crown-light', [0, 1, 2, 3, 4, 5, 6, 7]);
const CROWN = { frames: CROWN_LIGHT, x: 604, y: 152, period: 9 };

const BREATHES = [0, 1, 2, 3, 3, 2, 1];
const LAMPS = [
  { frames: poses('plat-mast-light', BREATHES), x: 755, y: 37, period: 10 },
  { frames: poses('plat-mast-low-light', BREATHES), x: 477, y: 75, period: 13, phase: 40 },
];

const EGRET = {
  x: 236,
  foot: 168,
  frames: poses('plat-egret', [0, 0, 1, 2, 2, 1, 0, 3, 3, 0]),
  period: 34,
  flees: { near: 52, frames: EGRET_BEAT, period: 5, vx: 1.5, vy: 1.3, ticks: 190 },
};

const dove = (x, foot, extra = {}) => ({
  x,
  foot,
  frames: poses('plat-dove', [0, 0, 1, 0, 1, 1, 0, 0]),
  period: 19,
  flees: { near: 48, frames: poses('plat-dove', [2, 3]), period: 5, vx: 1.7, vy: 1.5, ticks: 130 },
  ...extra,
});

const LIZARD = {
  x: 452,
  foot: 136,
  frames: poses('plat-lizard', [0, 0, 0, 1, 1, 0]),
  period: 31,
  flees: {
    near: 38,
    frames: poses('plat-lizard', [2, 3]),
    period: 4,
    vx: 1.8,
    vy: 0,
    ticks: 22,
  },
};

const SQUIRREL = {
  x: 196,
  foot: 176,
  frames: poses('court-squirrel', [0, 0, 1, 0, 0, 0, 1, 1]),
  period: 23,
  flees: {
    near: 40,
    frames: poses('court-squirrel', [2, 2, 3, 3]),
    period: 3,
    vx: 1.7,
    vy: 0,
    ticks: 60,
  },
};

const BUTTERFLY_BEAT = poses('plat-butterfly', [0, 1, 2, 3, 2, 1]);
const butterfly = (from, to, start) => ({
  frames: BUTTERFLY_BEAT,
  from,
  to,
  speed: 0.34,
  every: 1300,
  start,
  bob: 9,
  period: 5,
});

// once their boss is down the lamps are out, and the same pixels lie in the metal's own ink
const OUT = ['plat-crown-out', 'plat-mast-out', 'plat-mast-low-out', 'plat-pipe-out'];
const SPOTS = [CROWN, ...LAMPS, { x: 546, y: 128 }];

const SHIP_LIGHTS = { kind: 'loops', plane: 'road', loops: [CROWN, ...LAMPS] };

export const PLATFORM_DARK = [
  {
    ...SHIP_LIGHTS,
    loops: OUT.map((frame, i) => ({ frames: [frame], x: SPOTS[i].x, y: SPOTS[i].y, period: 60 })),
  },
];

// the lights stop half way through the fade, as the dark comes up under them
export const PLATFORM_DAYBREAK = { fade: 260, airIn: 196, quench: [SHIP_LIGHTS] };

export const PLATFORM_AIR = [
  {
    kind: 'bcFlight',
    plane: 'back',
    parallax: 0.6,
    birds: [
      ...egretString({ from: [-80, 56], to: [720, 14], start: 420 }),
      swallow([-320, 58], [900, 30], 260),
      swallow([980, 40], [-320, 70], 40),
    ],
  },
  {
    kind: 'bcPerch',
    plane: 'road',
    perches: [
      EGRET,
      SQUIRREL,
      LIZARD,
      dove(326, 152, { phase: 12 }),
      dove(356, 144, { faces: 'left', phase: 77, vx: 1.4 }),
    ],
  },
  {
    kind: 'bcFlight',
    plane: 'front',
    birds: [butterfly([210, 128], [420, 96], 1100), butterfly([360, 104], [250, 138], 700)],
  },
  SHIP_LIGHTS,
  { kind: 'leaves', plane: 'back', count: 6, drift: 1, wind: 0.26, shapes: 'leaves' },
  { kind: 'motes', plane: 'front', count: 16, drift: 0.9, top: 40, bottom: 178 },
];

const POSED = ['egret', 'lizard', 'butterfly', 'dove'];

export const PLATFORM_FX = [
  ...OUT,
  ...CROWN_LIGHT,
  ...poses('plat-mast-light', [0, 1, 2, 3]),
  ...poses('plat-mast-low-light', [0, 1, 2, 3]),
  ...POSED.flatMap((name) => poses(`plat-${name}`, [0, 1, 2, 3])),
  ...poses('court-squirrel', [0, 1, 2, 3]),
  ...EGRET_BEAT,
  ...SWALLOW_BEAT,
];

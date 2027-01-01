import {
  EGRET_BEAT,
  egretString,
  peacock,
  PEACOCK_FX,
  poses as posesOf,
  swallow,
  SWALLOW_BEAT,
} from './banteay-srei-dawn-birds.js';

const poses = (name, order) => posesOf(`yard-${name}`, order);

const HEN_WALKS = poses('hen', [4, 5]);
const CHICK_RUNS = poses('chick', [2, 0]);

const hen = (x, foot, phase = 0) => ({
  x,
  foot,
  phase,
  frames: poses('hen', [0, 1, 2, 3, 2, 3, 1, 0]),
  period: 16,
  flees: { near: 42, frames: HEN_WALKS, period: 5, vx: 1.4, vy: 0, ticks: 70 },
});

const chick = (x, foot, phase = 0) => ({
  x,
  foot,
  phase,
  frames: poses('chick', [0, 1, 1, 0, 3, 0, 1]),
  period: 13,
  flees: { near: 36, frames: CHICK_RUNS, period: 4, vx: 1.6, vy: 0, ticks: 60 },
});

// it wades the far field, so it is counted on that layer's own plane, where no hero comes
const FIELD = 0.3;
const egret = (x, foot) => ({
  x,
  foot,
  frames: poses('egret', [1, 1, 0, 1, 2, 1, 3, 4, 3, 1]),
  period: 40,
});

// the bank half way out, where the buffalo grazes
const BANK = 0.5;
const BUFFALO = {
  x: 172,
  foot: 173,
  frames: poses('buffalo', [0, 0, 2, 3, 3, 2, 3, 3, 2, 0, 1, 0, 1]),
  period: 34,
};

const ROOST = egretString({ from: [-130, 82], to: [470, 34], start: 420 });

const SMOKE = [0, 1, 2, 3, 4, 5, 6, 7];

const works = (name, order) => posesOf(`road-${name}`, order);
const WHEEL_TURNS = works('wheel', [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);
const HOIST_SWINGS = works('hoist', [2, 3, 4, 4, 3, 2, 1, 0, 0, 1]);

// what lives far out goes behind the nearer layers: no buffalo walks before a tree of the yard
export const BEHIND_THE_BANK = [
  { kind: 'bcFlight', parallax: 0.13, birds: ROOST },
  { kind: 'bcPerch', parallax: FIELD, perches: [egret(96, 175)] },
];
export const BEHIND_THE_TREES = [{ kind: 'bcPerch', parallax: BANK, perches: [BUFFALO] }];

export const ROAD_AIR = [
  { kind: 'mist', plane: 'back', y: 142, height: 30, drift: 0.3, strength: 0.8 },
  {
    kind: 'bcFlight',
    plane: 'back',
    parallax: 0.8,
    birds: [
      swallow([-320, 96], [900, 58], 600),
      swallow([-352, 104], [868, 70], 600),
      swallow([1000, 70], [-320, 92], 180),
    ],
  },
  {
    kind: 'loops',
    plane: 'back',
    loops: [
      { frames: poses('smoke', SMOKE), x: -155, foot: 163, period: 9, alpha: 0.5 },
      { frames: poses('smoke', SMOKE), x: 752, foot: 46, period: 10, alpha: 0.5 },
      { frames: WHEEL_TURNS, x: 588, foot: 200, period: 7 },
      { frames: HOIST_SWINGS, x: 1022, foot: 170, period: 14 },
    ],
  },
  {
    kind: 'bcPerch',
    plane: 'road',
    perches: [
      hen(77, 184),
      chick(31, 184, 20),
      chick(45, 184, 61),
      // by the Causeway's first stones
      peacock(1254, 168, { from: 1246, to: 1268, speed: 0.22, rest: 260 }),
    ],
  },
  { kind: 'leaves', plane: 'back', count: 7, drift: 1, wind: 0.22, shapes: 'leaves' },
  { kind: 'motes', plane: 'front', count: 16, drift: 0.9, top: 90, bottom: 178 },
];

export const ROAD_FX = [
  ...poses('hen', [0, 1, 2, 3, 4, 5]),
  ...poses('chick', [0, 1, 2, 3]),
  ...poses('egret', [0, 1, 2, 3, 4]),
  ...poses('smoke', SMOKE),
  ...poses('buffalo', [0, 1, 2, 3]),
  ...EGRET_BEAT,
  ...PEACOCK_FX,
  ...SWALLOW_BEAT,
  ...WHEEL_TURNS,
  ...new Set(HOIST_SWINGS),
];

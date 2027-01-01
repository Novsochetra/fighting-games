import {
  EGRET_BEAT,
  egretString,
  peacock,
  PEACOCK_FX,
  poses,
  swallow,
  SWALLOW_BEAT,
} from './banteay-srei-dawn-birds.js';

const SMOKE = poses('yard-smoke', [0, 1, 2, 3, 4, 5, 6, 7]);

const MONKEY_RUNS = poses('way-monkey', [5, 6]);

const monkey = (x, foot, order, extra = {}) => ({
  x,
  foot,
  frames: poses('way-monkey', order),
  period: 38,
  flees: { near: 44, frames: MONKEY_RUNS, period: 5, vx: 1.9, vy: 0, ticks: 45 },
  ...extra,
});

// on the gallery's two beams
const BEAM = 90;
const MONKEYS = [
  monkey(124, BEAM, [0, 1, 1, 0, 3, 2, 1, 0]),
  monkey(374, BEAM, [3, 0, 2, 2, 0, 1, 1, 0], { phase: 71, faces: 'left' }),
];

// no bird of the far lake flies before a tree of the road
export const BEHIND_THE_TREES = [
  {
    kind: 'bcFlight',
    parallax: 0.6,
    birds: egretString({ from: [-60, 84], to: [900, 30], start: 900 }),
  },
];

export const WAY_AIR = [
  { kind: 'mist', plane: 'back', y: 150, height: 26, drift: 0.24, strength: 0.6 },
  {
    kind: 'bcFlight',
    plane: 'back',
    parallax: 0.8,
    birds: [
      swallow([-320, 60], [1000, 34], 300),
      swallow([1100, 46], [-320, 88], 640),
      swallow([1130, 54], [-290, 80], 640),
    ],
  },
  {
    kind: 'loops',
    plane: 'back',
    loops: [{ frames: SMOKE, x: 436, foot: 144, period: 10, alpha: 0.5 }],
  },
  {
    kind: 'bcPerch',
    plane: 'road',
    perches: [peacock(752, 184, { from: 760, to: 784, speed: 0.22, rest: 300 }), ...MONKEYS],
  },
  { kind: 'leaves', plane: 'back', count: 8, drift: 1, wind: 0.24, shapes: 'leaves' },
  { kind: 'motes', plane: 'front', count: 18, drift: 0.9, top: 60, bottom: 178 },
];

export const WAY_FX = [
  ...PEACOCK_FX,
  ...poses('way-monkey', [0, 1, 2, 3, 5, 6]),
  ...SMOKE,
  ...EGRET_BEAT,
  ...SWALLOW_BEAT,
];

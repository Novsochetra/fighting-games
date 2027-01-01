import {
  EGRET_BEAT,
  egretString,
  poses as posesOf,
  swallow,
  SWALLOW_BEAT,
} from './banteay-srei-dawn-birds.js';

const poses = (name, order) => posesOf(`moat-${name}`, order);

const FISHES = [0, 0, 1, 1, 2, 1, 0, 1, 2, 3, 3, 0];
const egret = (x, foot, extra = {}) => ({
  x,
  foot,
  frames: poses('egret', FISHES),
  period: 26,
  flees: { near: 46, frames: EGRET_BEAT, period: 4, vx: 1.5, vy: -0.9, ticks: 150 },
  ...extra,
});

const KINGFISHER = {
  x: 119,
  foot: 128,
  frames: poses('kingfisher', [0, 0, 1, 0, 1, 1, 0]),
  period: 31,
  flees: {
    near: 52,
    frames: poses('kingfisher', [3, 3, 2]),
    period: 4,
    vx: 2.4,
    vy: -0.5,
    ticks: 120,
  },
};

const CORMORANT = {
  x: 676,
  foot: 99,
  frames: poses('cormorant', [0, 0, 1, 0, 0, 0, 1, 3, 2, 2, 3, 1]),
  period: 33,
};

const MONITOR = {
  x: 330,
  foot: 129,
  frames: poses('monitor', [0]),
  period: 60,
  stalks: {
    from: 308,
    to: 346,
    speed: 0.16,
    rest: 210,
    frames: poses('monitor', [0, 1, 2, 3]),
    period: 12,
  },
  flees: { near: 50, frames: poses('monitor', [0, 1, 2, 3]), period: 4, vx: 1.5, vy: 0, ticks: 40 },
};

const PADDLE = [0, 0, 1, 0, 2, 0, 3, 0];
const duck = (name, x, { from, to, phase = 0 }) => ({
  x,
  foot: 194,
  phase,
  frames: poses(name, PADDLE),
  period: 24,
  stalks: { from, to, speed: 0.12, rest: 160, frames: poses(name, [0, 0, 1]), period: 30 },
});

export const MOAT_AIR = [
  { kind: 'mist', plane: 'back', y: 146, height: 22, drift: 0.2, strength: 0.4 },
  {
    kind: 'bcFlight',
    plane: 'back',
    parallax: 0.5,
    birds: [
      ...egretString({ from: [-80, 74], to: [760, 26], start: 260 }),
      swallow([-320, 70], [900, 40], 500),
      swallow([1000, 50], [-320, 84], 90),
    ],
  },
  {
    kind: 'bcPerch',
    plane: 'road',
    perches: [
      egret(-114, 168),
      egret(121, 196, { phase: 143 }),
      KINGFISHER,
      CORMORANT,
      MONITOR,
      duck('duck', 118, { from: 104, to: 172 }),
      duck('duckling', 98, { from: 84, to: 152, phase: 9 }),
    ],
  },
  { kind: 'leaves', plane: 'back', count: 7, drift: 1, wind: 0.22, shapes: 'leaves' },
  { kind: 'motes', plane: 'front', count: 14, drift: 0.9, top: 60, bottom: 178 },
];

const ANIMALS = ['egret', 'cormorant', 'duck', 'duckling', 'kingfisher', 'monitor'];

export const MOAT_FX = [
  ...ANIMALS.flatMap((name) => poses(name, [0, 1, 2, 3])),
  ...EGRET_BEAT,
  ...SWALLOW_BEAT,
];

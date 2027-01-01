import { poses } from './banteay-srei-dawn-birds.js';

const MACHINE_LIGHT = poses('hall-machine-light', [0, 1, 2, 3, 4, 5, 6, 7]);
const MACHINE = { frames: MACHINE_LIGHT, x: 660, y: -9, period: 9 };

// from the hole to the dark and back, as real bats do: never straight, never at rest
const BAT_BEAT = poses('hall-bat', [0, 1, 2, 3]);
const bat = (from, to, start, extra = {}) => ({
  frames: BAT_BEAT,
  from,
  to,
  speed: 1.1,
  every: 1040,
  start,
  bob: 11,
  period: 4,
  ...extra,
});

const TOAD = {
  x: 780,
  foot: 128,
  frames: poses('hall-toad', [0, 0, 1, 0, 1, 1, 0, 0]),
  period: 24,
  faces: 'left',
  flees: { near: 42, frames: poses('hall-toad', [2, 2, 3]), period: 7, vx: 1.5, vy: 0, ticks: 70 },
};

const CRAB_WALKS = poses('hall-crab', [1, 2]);
const crab = (x, foot, { from, to, ...extra }) => ({
  x,
  foot,
  frames: poses('hall-crab', [0, 0, 3, 0, 3, 3, 0]),
  period: 30,
  stalks: { from, to, speed: 0.2, rest: 130, frames: CRAB_WALKS, period: 7 },
  flees: { near: 34, frames: CRAB_WALKS, period: 3, vx: 1.6, vy: 0, ticks: 60 },
  ...extra,
});

const FISH_UP = poses('hall-fish', [0, 1, 2, 3, 4]);
const QUIET = poses('hall-blank', [0]);
const fish = (x, rest, phase, extra = {}) => ({
  frames: [...Array(rest).fill(QUIET[0]), ...FISH_UP],
  x,
  y: -39,
  onWater: true,
  period: 6,
  phase,
  ...extra,
});

const drip = (x, y, fall) => ({ x, y, fall });
const DRIPS = {
  kind: 'trickle',
  plane: 'front',
  drift: 1,
  drops: true,
  emitters: [
    drip(190, 66, 94),
    drip(296, 46, 82),
    drip(440, 100, 94),
    drip(506, 56, 138),
    drip(720, 62, 66),
    drip(864, 84, 110),
  ],
};

// dust turning slowly in the day that comes down through the hole he fell by, and in the far one
const MOTES = {
  kind: 'coneMotes',
  plane: 'road',
  count: 13,
  cones: [
    { x: 118, top: 4, bottom: 144, width: 76 },
    { x: 790, top: 40, bottom: 150, width: 44 },
  ],
};

export const HALL_AIR = [
  {
    kind: 'bcFlight',
    plane: 'back',
    parallax: 0.9,
    birds: [
      bat([-60, 84], [700, 58], 120),
      bat([-90, 72], [700, 76], 138),
      bat([1100, 70], [180, 52], 620),
    ],
  },
  {
    kind: 'bcPerch',
    plane: 'road',
    perches: [
      TOAD,
      crab(892, 160, { from: 884, to: 902 }),
      crab(222, 176, { from: 212, to: 228, phase: 70 }),
    ],
  },
  { kind: 'mist', plane: 'back', y: 178, height: 18, drift: 0.12, strength: 0.3 },
  {
    kind: 'loops',
    plane: 'road',
    loops: [MACHINE, fish(310, 61, 0), fish(700, 83, 190, { flip: true })],
  },
  DRIPS,
  MOTES,
];

export const HALL_FX = [
  ...MACHINE_LIGHT,
  ...BAT_BEAT,
  ...poses('hall-toad', [0, 1, 2, 3]),
  ...poses('hall-crab', [0, 1, 2, 3]),
  ...FISH_UP,
  ...QUIET,
];

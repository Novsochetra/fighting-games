import { DRAGONFLIES } from './beng-mealea-crossing-life.js';
import { landingWater } from './beng-mealea-crossing-landing.js';
import { RAFT_AIR } from './beng-mealea-crossing-raft.js';
import { numbered, ordered } from './beng-mealea-frames.js';

// a breath of wind crosses the open water, on this side of the drowned avenue's last columns
const GUST = [
  { y: 183, from: -240, to: 740, speed: 0.8, every: 1500, start: -500 },
  { y: 180, from: -200, to: 700, speed: 0.6, every: 1900, start: 300 },
].map((trail) => ({ ...trail, frames: ['crossing-gust'], parallax: 0.9 }));

// now and then a few egrets go up the moat together, low, before the far bank's trees
const EGRETS = {
  frames: numbered('crossing-egrets', 4),
  y: 112,
  from: 760,
  to: -260,
  speed: 0.7,
  every: 2000,
  start: -500,
  period: 8,
  parallax: 0.8,
  solid: true,
  blend: 'source-over',
};

const OVER_WATER = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'back',
  trails: [
    ...GUST.map((trail) => ({ ...trail, period: 60, solid: true, blend: 'source-over' })),
    EGRETS,
  ],
};

const drip = (name) => [...ordered(name, '012345678'), ...Array(12).fill(`${name}-0`)];
const DRIPS = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: drip('crossing-drip-low'), x: 118, phase: 0 },
    { frames: drip('crossing-drip-low'), x: 139, phase: 70 },
    { frames: drip('crossing-drip'), x: 484, phase: 30 },
    { frames: drip('crossing-drip'), x: 513, phase: 120 },
  ].map((place) => ({ ...place, foot: 196, period: 6 })),
};

const RINGS = ordered('crossing-ring', '0123455555555555');

const WATER = {
  kind: 'loops',
  plane: 'back',
  loops: [
    { frames: RINGS, x: 40, y: 172, period: 9, parallax: 0.8 },
    { frames: RINGS, x: 250, y: 166, period: 10, phase: 60, parallax: 0.7 },
    { frames: RINGS, x: 470, y: 174, period: 9, phase: 100, parallax: 0.8 },
  ],
};

// what goes by before the fight: groups of lily leaves, lower on the screen than the raft's own shade. No
// two on one screen are alike. [which, where]
const PADS = [
  [3, -110],
  [1, 60],
  [4, 215],
  [2, 372],
  [0, 540],
  [5, 690],
].map(([group, x]) => ({
  frames: [`crossing-new-pads-${group}`],
  x,
  foot: 216,
  period: 60,
  parallax: 1.3,
}));

const FOREGROUND = {
  kind: 'loops',
  plane: 'front',
  loops: [...PADS],
};

export const CROSSING_AIR = [
  OVER_WATER,
  { kind: 'glints', plane: 'back', count: 8, top: 150, bottom: 182, drift: 0.3, seed: 7 },
  { kind: 'glints', plane: 'front', count: 6, top: 197, bottom: 212, drift: 1, seed: 21 },
  WATER,
  DRAGONFLIES,
  FOREGROUND,
  RAFT_AIR,
  landingWater(0),
  DRIPS,
];

import { DRAGONFLIES, LOTUS_PICKER } from './beng-mealea-crossing-life.js';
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

const GATE_LAMP = [
  { frames: ordered('flame-lamp', '01234567'), x: 756, foot: 136, period: 6 },
  { frames: ['halo-lamp-small'], x: 756, y: 132, alpha: 0.35, blend: 'lighter' },
];

const RINGS = ordered('ring', '0123455555555555');

const WIND = {
  kind: 'loops',
  plane: 'back',
  loops: [
    { frames: ordered('crossing-smoke', '0123'), x: 130, y: 88, period: 12, parallax: 0.36 },
    { frames: ordered('crossing-tussock', '0123'), x: 51, foot: 165, period: 24, parallax: 0.8 },
  ],
};

const WATER = {
  kind: 'loops',
  plane: 'back',
  loops: [
    ...GATE_LAMP,
    { frames: RINGS, x: 40, y: 172, period: 9, parallax: 0.8 },
    { frames: RINGS, x: 250, y: 166, period: 10, phase: 60, parallax: 0.7 },
    { frames: RINGS, x: 470, y: 174, period: 9, phase: 100, parallax: 0.8 },
  ],
};

// what goes by before the fight: patches of lily leaves, lower on the screen than the raft's own shade,
// and what stands up among them, no taller than the raft's bamboo. No two on one screen are alike.
// [which, where, how long it takes to rock]
const PADS = [
  [3, -110, 58],
  [1, 30, 46],
  [4, 175, 62],
  [2, 330, 52],
  [6, 455, 68],
  [5, 560, 38],
  [7, 664, 74],
  [0, 742, 44],
].map(([patch, x, period]) => ({
  frames: ordered(`crossing-pads-${patch}`, '01'),
  x,
  foot: 216,
  period,
  parallax: 1.3,
}));

const FOREGROUND = {
  kind: 'loops',
  plane: 'front',
  loops: [
    // gone before the quay's stones come in under it
    {
      frames: ordered('crossing-raft-gold', '012'),
      x: 86,
      y: 206,
      period: 11,
      parallax: 0.06,
      comesOn: [760, 720],
    },
    ...PADS,
  ],
};

// the lake goes on under the landing's boards, from its first pile on
const LANDING = {
  kind: 'loops',
  plane: 'front',
  loops: [{ frames: ordered('crossing-landing-water', '012'), x: 756, foot: 217, period: 15 }],
};

export const CROSSING_AIR = [
  OVER_WATER,
  WIND,
  { kind: 'glints', plane: 'back', count: 8, top: 150, bottom: 182, drift: 0.3, seed: 7 },
  { kind: 'glints', plane: 'front', count: 6, top: 197, bottom: 212, drift: 1, seed: 21 },
  WATER,
  LOTUS_PICKER,
  DRAGONFLIES,
  FOREGROUND,
  RAFT_AIR,
  LANDING,
  DRIPS,
];

import { air, HIDE_TELL, lights, loops, movers } from './phnom-banan-air-kit.js';
import { glowing, mist, motes, shaft, smoke } from './phnom-banan-air-light.js';
import { bat, burst } from './phnom-banan-air-small.js';
import { drips } from './phnom-banan-air-water.js';

// where the painted fall lands, on the columns' own depth
const FALL = { x: 283, foot: 150, parallax: 0.4 };

// off the tips of the roof's great teeth
const wet = drips([
  [92, [54, 160], { every: 256 }],
  [120, [64, 144], { every: 344, start: 140 }],
  [302, [86, 152], { every: 216, start: 70 }],
  [339, [60, 192], { every: 304, start: 210 }],
  [521, [74, 144], { every: 368, start: 30 }],
  [806, [82, 152], { every: 240, start: 110 }],
  [1005, [54, 136], { every: 320, start: 180 }],
]);

const roost = burst(244, 66, {
  every: 896,
  start: 300,
  ways: [
    [-180, 24],
    [-110, -6],
    [150, 8],
    [200, 56],
    [-60, 62],
  ],
});

const farRoost = burst(852, 78, {
  every: 1152,
  start: 940,
  ways: [
    [-190, 40],
    [170, -4],
    [96, 52],
    [-130, -10],
  ],
});

// thin smoke off the torches, straight up in the still air
const torches = [
  [300, 106],
  [468, 90],
  [660, 82],
  [932, 98],
].map(([x, foot], i) => smoke(x, foot, { phase: i * 3, alpha: 0.6 }));

// the crystals' own light on the dark behind them, and the pit prop's lantern
const lamps = [
  glowing('halo-aqua', 742, 132, { alpha: 0.9 }),
  glowing('halo-aqua', 716, 46, { alpha: 0.6 }),
  glowing('halo-aqua', 956, 100, { alpha: 0.6 }),
  glowing('halo-honey', 790, 148, { alpha: 0.8 }),
  glowing('halo-honey', 772, 58, { alpha: 0.6 }),
  glowing('halo-honey', 1044, 102, { alpha: 0.7 }),
  glowing('halo', 836, 106, { flicker: 0.25, alpha: 0.9 }),
];

export const DEEP_AIR = air(
  [
    lights(
      'back',
      shaft('cold', 22, 0, { alpha: 0.85, pulse: 660 }),
      shaft('cold-thin', 70, 4, { alpha: 0.7, pulse: 490 }),
      glowing('pool-cold', 80, 166, { alpha: 0.8 }),
    ),
    lights('road', ...lamps),
    loops('back', torches),
    loops('road', wet.beads),
    movers(
      'back',
      roost.movers,
      farRoost.movers,
      motes('-cold', 36, [40, 160], { count: 12, wide: 66 }),
      motes('-cold', 716, [70, 170], { count: 9, wide: 90 }),
      bat([470, 60], [120, 96], { every: 620, start: 80 }),
      bat([700, 84], [1010, 50], { every: 810, start: 400 }),
      bat([1190, 62], [860, 104], { every: 990, start: 700, ticks: 150 }),
    ),
    movers('road', wet.drops),
    HIDE_TELL,
  ],
  {
    'deep-haze': [
      loops(
        'back',
        mist(FALL.x - 18, FALL.foot, { parallax: FALL.parallax }),
        mist(FALL.x + 22, FALL.foot + 3, { parallax: FALL.parallax, phase: 4, alpha: 0.8 }),
        {
          frames: ['air-shaft-cold-thin'],
          x: FALL.x - 7,
          y: 20,
          alpha: 0.7,
          blend: 'lighter',
          parallax: FALL.parallax,
        },
      ),
    ],
  },
);

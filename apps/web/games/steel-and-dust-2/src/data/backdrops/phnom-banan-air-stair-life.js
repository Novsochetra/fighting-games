import { flock, visitor } from './phnom-banan-air-birds.js';
import { loops, movers, row } from './phnom-banan-air-kit.js';
import { butterfly, dragonfly, litter } from './phnom-banan-air-small.js';
import { LEAPING_MACAQUE } from './phnom-banan-air-stair-monkeys.js';
import { leaper } from './phnom-banan-air-water.js';

const POND = 196;

export const STAIR_LIFE = [
  loops('road', LEAPING_MACAQUE.loops),
  movers('road', LEAPING_MACAQUE.movers),
  movers(
    'road',
    visitor(
      'myna',
      [
        [-60, 66],
        [38, row(8)],
        [300, 40],
      ],
      { stay: 760, every: 1900, start: 200 },
    ),
    visitor(
      'myna',
      [
        [640, 40],
        [372, row(96)],
        [200, 20],
      ],
      { stay: 620, every: 2500, start: 1300 },
    ),
    butterfly(62, 150, { reach: [30, 14] }),
    butterfly(600, 104, { kind: 'orange', reach: [40, 14], start: 380 }),
    butterfly(724, 96, { reach: [26, 12], start: 900 }),
    butterfly(1190, 92, { kind: 'orange', reach: [30, 10], start: 140 }),
    dragonfly(
      [
        [486, 170],
        [516, 164],
        [532, 172],
        [500, 158],
      ],
      { start: 60 },
    ),
    dragonfly(
      [
        [668, 186],
        [700, 180],
        [734, 188],
        [690, 176],
      ],
      { start: 400 },
    ),
  ),
  movers('road', leaper(-86, POND, { every: 620, start: 90, span: 24, height: 14 })),
  movers('road', leaper(676, POND, { every: 760, start: 420, span: 26, height: 18 })),
  movers(
    'road',
    litter([-40, 150], [70, row(0) - 1], { kind: 'petal', count: 6, start: 90, lies: true }),
    litter([244, 370], [64, row(48) - 1], { kind: 'petal', count: 4, start: 300, lies: true }),
    litter([460, 540], [120, row(0)], { kind: 'leaf', count: 2, start: 500, floats: 14 }),
    litter([600, 820], [44, row(48) - 1], { kind: 'leaf', count: 3, start: 40, lies: true }),
    litter([1010, 1190], [50, row(64) - 1], { kind: 'leaf-dry', count: 3, start: 210, lies: true }),
  ),
];

export const STAIR_BIRDS = [
  movers('back', flock([430, 126], [-40, 108], { count: 7, every: 2400 })),
];

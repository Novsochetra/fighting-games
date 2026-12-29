import { diver, flock, visitor } from './phnom-banan-air-birds.js';
import { air, HIDE_TELL, held, loops, movers, row } from './phnom-banan-air-kit.js';
import { boat, butterfly, dragonfly } from './phnom-banan-air-small.js';
import { leaper } from './phnom-banan-air-water.js';

// on what is left of an older bridge's post
const kingfisher = diver(58, 176, { water: 196, reach: 26, start: 40 });

const sampan = {
  frames: held('dress/br-sampan', 1),
  parallax: 0.85,
  path: { kind: 'stream', x: 120, y: 181, speed: 0.13, cycle: 1500, width: 114 },
};

export const BRIDGE_AIR = air(
  [
    movers('back', sampan, kingfisher.movers),
    loops('back', { frames: ['dress/pier-stump-tall'], x: 58, foot: 216 }, kingfisher.perch),
    movers(
      'road',
      visitor(
        'myna',
        [
          [560, 44],
          [358, row(112)],
          [180, 24],
        ],
        { stay: 900, every: 2200 },
      ),
      visitor(
        'egret',
        [
          [800, 70],
          [958, row(0)],
          [1080, 48],
        ],
        { stay: 1000, start: 800 },
      ),
      leaper(552, 196, { every: 400, start: 100 }),
      leaper(632, 196, { every: 570, start: 380, span: -28, height: 26 }),
      dragonfly([
        [520, 176],
        [548, 166],
        [566, 180],
        [534, 184],
      ]),
      butterfly(930, 160, { reach: [30, 10], start: 250 }),
    ),
    HIDE_TELL,
  ],
  {
    'br-mid': [
      movers(
        'back',
        flock([428, 116], [-40, 126], { count: 6, every: 2000, start: 300 }),
        flock([-30, 148], [420, 166], { kind: 'swallow', count: 3, every: 1300 }),
        boat('fish', 155, { parallax: 0.16, speed: -0.055, x: 520, cycle: 940 }),
        boat('mat', 169, { parallax: 0.22, speed: 0.09, x: 60, cycle: 1100 }),
      ),
    ],
  },
);

import { flock, visitor } from './phnom-banan-air-birds.js';
import { hopper } from './phnom-banan-air-frog.js';
import { air, frames, HIDE_TELL, lights, loops, movers, row } from './phnom-banan-air-kit.js';
import { causticRoof, dapple, shaft } from './phnom-banan-air-light.js';
import { RIVER_BEHIND } from './phnom-banan-air-river-far.js';
import { butterfly, dragonfly, litter } from './phnom-banan-air-small.js';
import { leaper, paintedFall } from './phnom-banan-air-water.js';
import { WATER_WHEEL } from './phnom-banan-stream.js';

const FROG = hopper(
  'frog',
  [
    [-30, row(0)],
    [-8, row(0)],
  ],
  { start: 70 },
);

const TOLL_BAR = {
  kind: 'pbTollBar',
  plane: 'road',
  frames: frames('dress/rb-toll', 8),
  period: 6,
  x: 1062,
  foot: row(48) + 1,
};

const moving = air(
  [
    TOLL_BAR,
    loops('back', { ...WATER_WHEEL, x: 346, foot: 204 }),
    loops(
      'road',
      // the trough runs over, and down the bank into the river
      paintedFall(431, 199, { size: 'mid', phase: 3 }),
      { frames: frames('river-smoke', 12), period: 7, x: 900, foot: row(56) - 25, alpha: 0.5 },
      // the river's light on the walls of its caves
      causticRoof(458, 192, { alpha: 0.34 }),
      causticRoof(788, 192, { phase: 31, alpha: 0.34 }),
      dapple(818, row(56), { phase: 2 }),
      dapple(906, row(56), { kind: 'b' }),
      FROG.sits,
    ),
    // sun through the rain tree's crown
    lights(
      'road',
      shaft('gold-thin', 846, 62, { alpha: 0.5 }),
      shaft('gold', 884, 58, { alpha: 0.42, pulse: 680 }),
    ),
    movers(
      'back',
      flock([430, 126], [-40, 102], { kind: 'near', count: 2, every: 2300, start: 700 }),
      dragonfly([
        [420, 138],
        [446, 128],
        [432, 146],
        [458, 140],
      ]),
    ),
    movers(
      'road',
      visitor(
        'myna',
        [
          [180, 56],
          [262, row(40)],
          [430, 34],
        ],
        { stay: 820, every: 2000, start: 300 },
      ),
      dragonfly(
        [
          [244, 178],
          [270, 170],
          [298, 180],
          [262, 164],
        ],
        { start: 190 },
      ),
      butterfly(36, 148, { reach: [26, 10] }),
      butterfly(884, 96, { kind: 'orange', reach: [34, 14], start: 610 }),
      FROG.hops,
      leaper(938, 196, { every: 430, start: 40, span: 24, height: 17 }),
      leaper(838, 196, { every: 610, start: 330, span: -26, height: 15 }),
    ),
    movers(
      'front',
      litter([806, 990], [58, row(56) - 1], { kind: 'leaf-dry', count: 4, lies: true }),
    ),
    HIDE_TELL,
  ],
  RIVER_BEHIND,
);

export const RIVER_AIR = { ...moving, fx: [...moving.fx, ...TOLL_BAR.frames] };

import { flock, diver, visitor } from './phnom-banan-air-birds.js';
import { frames, loops, movers, onParallax } from './phnom-banan-air-kit.js';
import { boat } from './phnom-banan-air-small.js';

const CALF = [0, 0, 0, 1, 1, 0, 0, 1, 1, 1].map((pose) => `dress/rb-calf-${pose}`);
const WADER = [0, 0, 0, 0, 1, 1, 1, 1, 1, 0].map((pose) => `dress/rb-wader-${pose}`);

const kingfisher = diver(180, 142, { water: 179, reach: 20, start: 120, plane: 'far' });

// what moves between the river's far layers: egrets crossing the sky, boats on the wide water, the
// buffalo cooling themselves in it, and a kingfisher that fishes from a stake
export const RIVER_BEHIND = {
  'river-shore': [
    movers(
      'back',
      flock([424, 118], [-40, 104], { count: 5, every: 2100, start: 60 }),
      boat('fish', 151, { parallax: 0.1, speed: -0.045, x: 262, cycle: 860 }),
      boat('mat', 167, { parallax: 0.14, speed: 0.07, x: 26, cycle: 1020 }),
    ),
  ],
  'river-standing': [
    loops(
      'back',
      { frames: WADER, period: 26, x: 215, foot: 182, parallax: 0.55 },
      { frames: CALF, period: 21, x: 256, foot: 183, parallax: 0.55 },
      { frames: frames('ring', 4), period: 16, x: 236, y: 178, alpha: 0.7, parallax: 0.55 },
      onParallax(0.55, [{ frames: ['river-stake'], x: 180, foot: 188 }, kingfisher.perch]),
    ),
    movers(
      'back',
      onParallax(0.55, [
        kingfisher.movers,
        visitor(
          'egretFar',
          [
            [-260, 84],
            [-68, 167],
            [150, 56],
          ],
          { stay: 760, every: 1900 },
        ),
      ]),
    ),
  ],
};

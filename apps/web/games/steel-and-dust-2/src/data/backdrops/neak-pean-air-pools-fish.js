import { frames, movers } from './neak-pean-air-kit.js';
import { fish, shoal } from './neak-pean-air-life.js';

// carp as brown as its silt
const swims = (kind, span, y, options) => ({
  ...fish('carp', span, y, options),
  frames: frames(`dress/pool-fish-${kind}`, 4),
});

// one of the False Naga's drones, still as a pike over the last pool's bed, that darts off and looks
// from another place (np_false_naga_lake.py)
const LOOKOUT = {
  ...swims('brown', [0, 0], 0),
  frames: frames('dress/np-drone', 4),
  path: {
    kind: 'hover',
    spots: [
      [822, 151],
      [827, 154],
      [818, 148],
    ],
    stay: 210,
    dart: 24,
  },
};

// no more than one barb on its own way beside the clear water's three in the first pool (neak-pean-drowned.js),
// and as much of it over the water's tint as those show
const BARBS = shoal([222, 318], 162, { count: 1, ticks: 610 });

export const BARBS_OVER = movers(
  'front',
  BARBS.map((barb) => ({ ...barb, alpha: 0.5 })),
);

export const FISH = movers(
  'road',
  BARBS,
  // one comes back with the emptied pool's water
  swims('brown', [500, 576], 170, { ticks: 340, start: 60 }),
);

// between the two stone lotuses, over the water's tint, which would eat it up; it stays there as the ride
// begins, which draws no `over` plane. As deep in the water as the barbs are, but still to be made out
export const DRONE = movers('front', { ...LOOKOUT, alpha: 0.62 });

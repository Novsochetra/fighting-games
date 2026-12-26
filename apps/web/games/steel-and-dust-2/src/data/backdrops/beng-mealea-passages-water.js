import { numbered } from './beng-mealea-frames.js';

// the black water the temple stands in, with the lamps that lie on it, from the wall before the zone to past the
// hoist (bm_new_passages_water.py)
const FOOT = {
  ...{ frames: numbered('pass-water', 3), period: 17 },
  ...{ x: 575, foot: 216, blend: 'source-over' },
};

// a drop gathers under a roof and falls into the water that stands there; it rests a long while between
const REST = 14;
const DRIP = numbered('drip-short', 9);
const dripping = (x, y, phase) => ({
  frames: [...DRIP, ...Array(REST).fill(DRIP[0])],
  ...{ x, y, period: 4, phase },
});

// through the door over the flood, in the squeeze, and into the drain beside the hoist
const DRIPS = [
  [290, 150, 0],
  [656, 158, 51],
  [980, 158, 23],
];

export const PASSAGES_WATER = [
  {
    kind: 'loops',
    plane: 'road',
    loops: [FOOT, ...DRIPS.map((drip) => dripping(...drip))],
  },
  { kind: 'puddleRings', plane: 'road', spots: DRIPS.map(([x]) => ({ x, y: 196 })) },
];

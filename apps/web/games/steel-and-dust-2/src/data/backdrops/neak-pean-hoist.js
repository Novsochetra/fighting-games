// the dredging hoist: a cradle let down through the raiders' pit under the pools and out of the
// Conduit's broken roof; its pictures are cut by concepts/stages/neak-pean/scripts/np_rides.py
import { hoistPit } from './neak-pean-hoist-pit.js';
import { flame, flicker, passing, playing } from './neak-pean-ride-parts.js';

// the wall's column under the deck's middle stands 332 in, and 60 into the screen as the ride ends
const WALL_X = -272;
const along = { drifts: 1 };
// the silt and stones the pools stand in, over the last rows of their own picture, which ends on a
// straight line; it comes up out of the murk as the lake's foot comes into sight
const LAKEBED = {
  name: 'ride/np-hoist-lakebed',
  x: WALL_X,
  from: -36,
  join: true,
  fade: [0, 0.012, 1, 1],
  ...along,
};

// the Conduit's aqua light catching the cradle's underside, once the last of the rock has gone by it
const BLOOM = {
  name: 'ride/np-hoist-bloom',
  x: 0,
  from: -66,
  parallax: 0,
  front: true,
  fade: [0.84, 0.9, 0.93, 0.99],
  ...along,
};

// crumbs off the broken roof, falling through the drain's light as the cradle comes by
const GRIT = playing('hoist-grit', {
  x: -8,
  from: 588,
  period: 5,
  front: true,
  fade: [0.7, 0.74, 0.92, 0.98],
  ...along,
});

// the fire pot's light on the wall and the cradle, and over whoever stands by it: the flame is 29 in from
// the screen's edge as the ride ends, on its post over their heads
const TORCHLIGHT = [0, 1, 2, 3].map((frame) => `np-torchlight-${frame}`);
const OVER_RIDERS = playing('torchlight-over', {
  x: 29 - 44,
  from: 79 - 44 - 216,
  parallax: 0,
  period: 5,
  front: true,
  fade: [0.06, 0.14, 0.86, 0.94],
  ...along,
});

// the wicks in the two galleries, by the wall's columns and rows: two candles of the left one's
// offerings, and the right one's lamp
const CANDLES = [
  [237, 321],
  [241, 318],
  [438, 321],
];
// a few threads that let go of the rim of the buried bell, by the wall's column and row
const DRIP = [424, 555];

export const NP_HOIST = {
  carrier: {
    name: 'ride/np-cradle-0',
    top: 129,
    ropes: [60],
    rope: 'ride/np-rope',
    dust: true,
    sway: { amount: 2, period: 150 },
    // no halo while it waits, which hung in the pools' open sky like a second sun
    glows: [{ names: TORCHLIGHT, at: [24, 68], size: [88, 88], alpha: 0.85 }],
    flickers: true,
    // its colours go dim as it comes down into the jade light, a step at a time
    frames: flicker([
      ['cradle', 0, 48],
      ['cradle-jade-0', 0.82, 3],
      ['cradle-jade-1', 0.87, 3],
      ['cradle-jade-2', 0.92, 5],
    ]),
  },
  cue: 'light',
  cueFades: 26,
  // the gallery floors the raiders wait on: the wall's row, and the screen columns under the
  // deck's middle as the ride ends
  lurk: { row: 352, spots: [-24, 144], from: 0.34, rise: 0.46 },
  // what they let fall after the cradle once beaten
  sack: 'ride/np-sack',
  lotus: false,
  carryFronts: 'clear',
  // the leaves over the pools go out of the top as the hoist braces
  overhead: ['pool-canopy'],
  ambient: [
    {
      kind: 'motes',
      plane: 'front',
      count: 12,
      drift: 0.3,
      top: 20,
      bottom: 200,
      during: [0.05, 0.45],
    },
    { kind: 'rain', plane: 'front', count: 7, speed: 4, length: 5, drift: 0, during: [0.55, 0.9] },
  ],
  shaft: {
    height: 640,
    seams: false,
    layers: [
      { name: 'ride/np-hoist-shaft', x: WALL_X, ...along },
      LAKEBED,
      ...CANDLES.map(([x, from]) => flame(WALL_X + x - 2, from, along)),
      playing('drip', { x: WALL_X + DRIP[0], from: DRIP[1], period: 9, ...along }),
      ...hoistPit(WALL_X),
      BLOOM,
      GRIT,
      OVER_RIDERS,
      // at both sides of the drop, each clear of the cradle's way across
      passing('hoist-side-l', 0, 230),
      passing('hoist-side-r', 360, 377),
    ],
  },
};

// the pit's mouth under the cradle and the raiders' sheer-legs over it, in the pools; the broken
// roof the cradle comes down through, in the Conduit
export const NP_HOIST_DRESS = {
  'np-hoist-pit': { file: 'dress/pool-pit', sink: 90 },
  'np-hoist-gantry': { file: 'dress/pool-gantry' },
  'np-hoist-mouth': { file: 'ride/np-hoist-mouth', anchor: 'left' },
};

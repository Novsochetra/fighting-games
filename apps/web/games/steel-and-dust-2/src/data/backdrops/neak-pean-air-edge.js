import { air, dressNamesOf, loops, movers, frames, HIDE_TELL } from './neak-pean-air-kit.js';
import { LAKE_LIGHT, LANDS_END } from './neak-pean-air-edge-land.js';
import {
  butterfly,
  dragonfly,
  FAR_VISITOR,
  fish,
  flock,
  litter,
  motes,
  spaced,
  swallow,
  visitor,
} from './neak-pean-air-life.js';
import { causticArch, leaper } from './neak-pean-air-water.js';
import { drips, legRings, mirrors, shines, sill, twinkles } from './neak-pean-air-edge-water.js';

// four egrets far off, each on its own beat and clear of the others
const APART = [
  { late: 0, off: 0 },
  { late: 40, off: -9 },
  { late: 74, off: 6 },
  { late: 118, off: -4 },
];

const EGRETS = spaced(flock([-90, 66], [430, 54], { count: APART.length, start: 500 }), APART);

// one more comes down in the shallows between the sluice and the tree, fishes there and goes on
const FISHER = visitor([560, 60], [330, 133], [40, 44], {
  parallax: 0.55,
  stay: 1500,
  every: 2100,
  start: 180,
  look: FAR_VISITOR,
});

const FAR = [movers('back', EGRETS, FISHER)];

// the water's light climbing the underside of the culvert
const LIGHT = [loops('road', causticArch(212, 26, { alpha: 0.4 }))];

const smoke = (x, foot, extra) => ({
  frames: frames('air-smoke', 8),
  period: 9,
  x,
  foot,
  alpha: 0.6,
  ...extra,
});

// a hearth of the village, on the paddies' own plane
const SMOKE = [
  loops('back', smoke(-2, 76, { parallax: 0.6, period: 13 })),
  // and the steam of the pot on the dyke
  loops('road', smoke(243, 109, { period: 11, alpha: 0.8 })),
];

const WET = [
  ...LANDS_END,
  loops('road', twinkles(), drips()),
  loops('front', mirrors(), shines(), legRings(), sill()),
];

const FISH = movers(
  'road',
  fish('carp', [170, 250], 205, { ticks: 420 }),
  fish('fry', [590, 650], 206, { ticks: 260, start: 80 }),
  fish('carp-small', [420, 470], 206, { ticks: 340, start: 40 }),
  fish('carp', [1010, 1110], 206, { ticks: 460, start: 150 }),
);

const LIFE = movers(
  'over',
  butterfly(86, 118),
  { ...butterfly(960, 130, { start: 70 }), frames: frames('dress/ed-butterfly', 2) },
  motes(536, [40, 118], { count: 9, wide: 80 }),
  dragonfly(
    [
      [700, 128],
      [748, 146],
      [836, 154],
      [772, 134],
    ],
    { kind: 'blue', start: 90 },
  ),
  swallow([20, 66], [520, 92], { start: 300 }),
  leaper(1040, 196, { every: 420 }),
);

const smallLeaves = (leaves) =>
  leaves.map((leaf) => ({
    ...leaf,
    frames: frames('dress/ed-leaf', 6),
    poses: { lying: ['dress/ed-leaf-5'] },
  }));

// behind whoever fights there, or they cross his face
const LEAVES = movers(
  'road',
  smallLeaves(litter([496, 640], [70, 118], { count: 3 })),
  litter([560, 690], [80, 118], { kind: 'turn-dry', count: 1, start: 240 }),
  litter([60, 140], [80, 150], { kind: 'turn-dry', count: 1, start: 60 }),
);

const own = air([...FAR, ...LIGHT, ...SMOKE, ...WET, FISH, LEAVES, LIFE, HIDE_TELL]);

// what its scene plays between the far layers has to be loaded with the rest
export const EDGE_AIR = { ...own, fx: [...own.fx, ...dressNamesOf([LAKE_LIGHT])] };

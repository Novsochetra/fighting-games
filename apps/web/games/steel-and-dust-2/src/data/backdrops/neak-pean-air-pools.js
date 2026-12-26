import { air, frames, lights, loops, movers, shaft, HIDE_TELL } from './neak-pean-air-kit.js';
import { butterfly, litter, motes, swallow } from './neak-pean-air-life.js';
import { BARBS_OVER, DRONE, FISH } from './neak-pean-air-pools-fish.js';
import { REFILL, WATER } from './neak-pean-air-pools-water.js';
import { leaper } from './neak-pean-air-water.js';

// a coin of sun through the leaves, `x` its left end; no brighter than the kerb's own light
const dapple = (x, ground, { kind = 'a', phase = 0 } = {}) => ({
  frames: frames(`air-dapple-${kind}`, 8),
  period: 13,
  phase,
  x: x + 36,
  y: ground - 1,
  alpha: 0.4,
  blend: 'lighter',
});

const SHAFTS = lights(
  'back',
  shaft('green-thin', -96, -6, { alpha: 0.7, pulse: 470 }),
  // each of these four comes down where the stones lie lit: the chapel's step, the dividing wall, the
  // sanctuary's water and the stone horse's kerb
  shaft('green', 42, -6, { alpha: 0.75 }),
  shaft('green', 390, -6, { alpha: 0.7, pulse: 610 }),
  shaft('green', 756, -6, { alpha: 0.8, pulse: 560 }),
  shaft('green', 926, -6, { alpha: 0.7, pulse: 430 }),
  shaft('green-thin', 250, -6, { alpha: 0.6, pulse: 390 }),
);

// the leaves' shade on the road's stones, and where the sun comes through them: two sheets from the
// offset -128 to 1152
const LIGHT = loops(
  'road',
  { frames: ['dress/pool-shade'], x: 512, y: 0, blend: 'multiply' },
  { frames: ['dress/pool-sun'], x: 512, y: 0, blend: 'lighter' },
);

const SUN = loops(
  'road',
  dapple(-108, 97, { phase: 23 }),
  dapple(66, 120),
  dapple(646, 120, { kind: 'b', phase: 17 }),
  dapple(984, 120, { phase: 55 }),
  dapple(1064, 120, { kind: 'b', phase: 90 }),
);

// the hoist's fire on its posts and the kerb by it
const LAMPS = loops('road', {
  frames: [0, 0, 1, 0, 2, 1].map((beat) => `dress/pool-torch-warm-${beat}`),
  period: 8,
  x: 1058,
  y: 14,
  blend: 'lighter',
});

const LIFE = movers(
  'over',
  leaper(300, 136, { every: 620, start: 80, span: 20 }),
  leaper(906, 136, { every: 760, start: 330, span: -18 }),
  motes(214, [40, 128], { count: 7, wide: 60 }),
  motes(486, [50, 170], { count: 7, wide: 60 }),
  motes(760, [40, 130], { count: 9, wide: 80 }),
);

// behind whoever fights there, or they cross his face
const LEAVES = movers(
  'road',
  litter([-110, -40], [30, 156], { kind: 'turn-fig', count: 1, start: 60 }),
  litter([150, 210], [30, 122], { kind: 'turn-fig', count: 1 }),
  litter([560, 640], [40, 118], { kind: 'turn-dry', count: 2, start: 90 }),
  litter([690, 900], [30, 134], { kind: 'petal', count: 4, start: 40 }),
  litter([1000, 1100], [30, 118], { kind: 'turn-fig', count: 1, start: 260 }),
);

// two swallows across the open sky, from one side of the screen to the other, so that neither shows
// out of nowhere
const pair = ([fromX, fromY], [toX, toY], { start }) =>
  [0, 14].map((late) => ({
    ...swallow([fromX, fromY - late], [toX, toY - late], { every: 900, start: start + late }),
    parallax: 0,
  }));

const WINGS = movers('over', butterfly(60, 98), butterfly(-70, 78, { start: 120 }));

// behind the trunks and the hoist, or they are blue specks on them
const SWALLOWS = movers(
  'back',
  pair([-20, 98], [410, 58], { start: 30 }),
  pair([410, 72], [-20, 104], { start: 470 }),
);

export const POOLS_AIR = air([
  SHAFTS,
  LIGHT,
  REFILL,
  FISH,
  BARBS_OVER,
  DRONE,
  WATER,
  SUN,
  LAMPS,
  LEAVES,
  LIFE,
  WINGS,
  SWALLOWS,
  HIDE_TELL,
]);

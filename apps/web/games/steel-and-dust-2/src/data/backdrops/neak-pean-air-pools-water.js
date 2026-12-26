import { fallOf } from './neak-pean-air-falls.js';
import { frames, loops } from './neak-pean-air-kit.js';
import { glitter } from './neak-pean-air-life.js';
import { causticArch, causticWall } from './neak-pean-air-water.js';

// the Four Pools' water in the air's terms: its pours, and what the emptied bed shows till it fills
// again

// each stone head's water (np_zone_pools_spouts.py): how fast its pour runs, and the bend it hangs
// from, whose middle lies `middle` px out from the mouth and whose end `ends` [x, y] from it
const FULL = { bends: frames('dress/pool-bend', 2), middle: 7, ends: [10, 9] };
const HEADS = {
  elephant: { ...FULL, speed: 2.4 },
  horse: { ...FULL, speed: 2.8 },
  lion: { bends: ['dress/pool-bend-thin'], middle: 9, ends: [16, 10], speed: 2 },
  ox: { bends: ['dress/pool-bend-muddy'], middle: 9, ends: [16, 10], speed: 1.7 },
};

// water that falls down to `to` or to the water, and the foam it stands in (np_water_pools.py)
const pour = (head, [x, top], to, options) => ({
  frames: [`dress/pool-pour-${head}`],
  period: 1,
  x,
  y: top,
  fall: {
    to,
    speed: HEADS[head].speed,
    foam: { frames: frames('dress/pool-foam', 4), period: 6, sink: 4 },
    ...options,
  },
});

// out of a stone mouth at (`x`, `y`): it bends over the lip, then falls
const spout = (head, [x, y], to, options = {}) => {
  const { bends, middle, ends } = HEADS[head];

  return [
    { frames: bends, period: 9, x: x + middle, y },
    pour(head, [x + ends[0], y + ends[1]], to, options),
  ];
};

const rings = (x, phase) => ({
  frames: frames('dress/pool-rings', 8),
  period: 7,
  phase,
  x,
  y: -1,
  onWater: true,
});

const landing = (x, phase = 0) => [
  rings(x, phase),
  { frames: frames('dress/pool-spray', 6), period: 6, phase, x, y: -16, onWater: true },
];

// the lake's row, where a pool with a higher water of its own stands behind the landing
const LAKE = 196;
const onLake = (pieces) =>
  pieces.map(({ y, ...piece }) => ({ ...piece, y: LAKE + y, onWater: false }));

const seep = (x, phase) => ({
  frames: frames('dress/pool-weep', 4),
  period: 8,
  phase,
  x,
  y: 189,
});

// a puddle of the emptied bed, gone once the water stands over it
const puddle = (x, name, period) => ({
  frames: frames(`dress/${name}`, 4),
  period,
  x,
  foot: 184,
  shows: [180, 182],
});

const DRY_BED = [
  puddle(493, 'pool-puddle-wide', 17),
  // the pour lands on the water that has come back, so its rings, its spray and its light on the wall
  // behind wait for that
  ...[...landing(493), causticWall(504, 146, { alpha: 0.5, phase: 40 })].map((piece) => ({
    ...piece,
    shows: [150, 146],
  })),
];

// the emptied pool as it comes back, out of the lion's mouth
export const REFILL = {
  kind: 'npRefill',
  plane: 'road',
  pool: 552,
  mouth: [487, 137],
  lands: 522,
  spout: frames('dress/pool-spout', 4),
  burst: { frames: frames('dress/pool-burst', 4), period: 5 },
};

export const WATER = loops(
  'road',
  // the weir at the way in: the causeway's water, out of the slot under its cap stone and into the lake
  { frames: ['dress/pool-weir'], x: -137, y: 165 },
  fallOf('dress/pool-fall', { x: -148, y: 176, wide: 22, to: LAKE }),
  onLake([rings(-137, 8)]),
  // out of the elephant's trunk, past the corner of the full pool, to the lake
  spout('elephant', [192, 151], LAKE, { outside: true }),
  onLake(landing(202, 5)),
  // out of the lion's mouth to the emptied bed, and out of the horse's to the lake
  spout('lion', [483, 138], 184),
  spout('horse', [706, 162], LAKE),
  landing(716, 3),
  // over the ox's lower lip, into the lake the raiders have muddied, where a drop at a time falls from
  // their bucket
  { frames: ['dress/pool-mud'], x: 1056, y: 196 },
  spout('ox', [995, 154], LAKE),
  landing(1011, 9),
  { frames: frames('dress/pool-drip', 8), period: 6, x: 1076, y: 173 },
  // what seeps out between the stones under two of the pools
  seep(318, 3),
  seep(874, 11),
  DRY_BED,
  causticWall(196, 124, { alpha: 0.5 }),
  causticWall(740, 92, { alpha: 0.45, phase: 30 }),
  // under the dredging stage, and along the sanctuary's lowest step
  causticArch(236, 82, { alpha: 0.4, phase: 12 }),
  causticArch(766, 46, { alpha: 0.4, phase: 24 }),
  causticArch(842, 46, { alpha: 0.4, phase: 48 }),
  glitter([
    [204, 137],
    [312, 137],
    [738, 137],
    [828, 137],
    [902, 137],
    [88, 197],
  ]),
);

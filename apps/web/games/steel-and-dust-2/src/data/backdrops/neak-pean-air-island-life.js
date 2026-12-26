// the Island's own small life and the light that plays on its stone, from pictures drawn for its one
// screen: offsets from the zone's left wall, rows the screen's
import { frames } from './neak-pean-air-kit.js';

const RISES = [0, 1, 2, 1];

// pictures cut to lie exactly on the sanctuary's layer: `x` their middle, `y` their top row, as
// np_zone_island_life.py prints them
// the lake laps where the sanctuary and the horse stand in it, their pictures broken in it, and shows
// them again in broken honey before the paving's end (np_zone_island_mirror.py)
const onLake = (palette) => [
  { frames: frames(`dress/is-shore${palette}`, 4), period: 14, x: 204, y: 112 },
  { frames: frames(`dress/is-mirror${palette}`, 4), period: 15, x: 227, y: 131 },
];

// while the island is robbed of its gold (np_zone_island_robbed.py)
export const ROBBED_LAKE = onLake('-robbed');

export const SANCTUARY_LIGHT = [
  ...onLake(''),
  // the trees' leaves turn to the sun a few bunches at a time
  { frames: frames('dress/is-shimmer', 4), period: 13, x: 145, y: 0 },
  // nets of light off the lake ripple over the serpents' coils
  { frames: frames('dress/is-ripple', 6), period: 9, x: 239, y: 100 },
  // the small lamp deep in the door breathes on its frame
  { frames: RISES.map((beat) => `dress/is-glow-${beat}`), period: 17, x: 235, y: 51 },
];

// the same light thrown up from the water on the two arches and the piers between them
export const VAULT_LIGHT = { frames: frames('dress/is-nets', 6), period: 9, x: 108, y: 156 };

// the far lake runs out in ever fewer waves over the nearer water of the pool before the kerb
// (np_zone_island_pool.py)
export const POOL_WAVES = { frames: frames('dress/is-pool', 4), period: 26, x: 240, y: 157 };

// the great tree's own roots over the stone that stands in them: they stay when it is carried off
// (np_zone_island_pedestals.py)
export const TREE_GRIP = { frames: frames('dress/is-tree-grip', 1), x: 17, y: 118 };

// the low sun once the water is free, laid as light over the noon (np_zone_island_glory.py): along
// every left edge, and its narrow path on the lake under the sanctuary
export const LOW_SUN = [
  { frames: frames('dress/is-rim', 4), period: 13, x: 149, y: 9 },
  { frames: frames('dress/is-road', 4), period: 11, x: 238, y: 133 },
];

// the light on the gate's steps and on the way behind it once the False Naga lies still
export const WAY_ON = {
  frames: RISES.map((beat) => `dress/is-way-${beat}`),
  period: 19,
  x: 332,
  y: 93,
};

// the great tree's shade in dapples on the paving, which stir as its crown does
export const LEAF_SHADE = { frames: frames('dress/is-dapple', 4), period: 34, x: 78, y: 137 };

// what grows before the two lower corners, out of the light (np_zone_island_front.py)
const LOTUS_POSES = [0, 1, 2, 3, 2, 1];

export const FRONT_PLANTS = [
  { frames: LOTUS_POSES.map((pose) => `dress/is-front-lotus-${pose}`), period: 31, x: 21, y: 167 },
  { frames: frames('dress/is-front-reeds', 4), period: 37, x: 365, y: 177 },
];

// one leaf at a time comes down off the great tree's bough onto the lake and leaves its ring: the
// fall takes `FALL` of each `EVERY` ticks, and the ring's beat starts as it ends
const EVERY = 640;
const FALL = 480;
const RING_BEAT = 8;

export const fallingLeaf = {
  frames: frames('air-turn-fig', 6),
  period: 11,
  path: { kind: 'cross', from: [46, 70], to: [64, 127], ticks: FALL, every: EVERY, sway: 7 },
};

export const leafRing = {
  frames: Array.from({ length: EVERY / RING_BEAT }, (_, i) => {
    const beat = i - FALL / RING_BEAT;

    return beat >= 0 && beat < 4 ? `air-ring-${beat}` : 'air-off';
  }),
  period: RING_BEAT,
  x: 64,
  y: 125,
};

// drops off the crowns of the two vaults, never two together, and the ring each leaves
const DROP_EVERY = 210;
const DROP_FALLS = 26;

export const drips = (...spots) =>
  spots.flatMap(([x, crown], i) => {
    const path = { every: DROP_EVERY + i * 34, start: i * 71 };

    return [
      {
        frames: ['air-mote'],
        path: { kind: 'cross', from: [x, crown], to: [x, 167], ticks: DROP_FALLS, ...path },
      },
      {
        frames: frames('air-ring', 4),
        path: { kind: 'once', x, y: 168, ticks: 32, ...path, start: path.start - DROP_FALLS },
      },
    ];
  });

const onIsland = (part, plane, look) => ({ kind: 'npIsland', part, plane, ...look });

// egrets that stand in the shallows about the paving, and go up as the False Naga breaks the water
export const EGRETS = onIsland('takeOff', 'back', {
  frames: frames('air-egret-mid', 8),
  stands: frames('air-egret-mid-stand', 3),
  after: 96,
  ticks: 150,
  birds: [
    { spot: [137, 132], to: [60, -24], flip: true },
    { spot: [287, 152], to: [404, 24], late: 5, flip: true },
  ],
});

// a dragonfly over the reeds, which is off after them
export const DRAGONFLY = onIsland('takeOff', 'over', {
  frames: frames('air-dragonfly-blue', 3),
  beat: 2,
  after: 104,
  ticks: 70,
  birds: [
    {
      hovers: {
        kind: 'hover',
        spots: [
          [350, 172],
          [362, 178],
          [373, 170],
        ],
        stay: 80,
        dart: 16,
      },
      to: [398, 60],
    },
  ],
});

// the light on the False Naga's own shape in the deep, frame for frame of the two strips it is drawn
// from there
const BURNS = {
  falseNagaDeep: frames('dress/is-deep-light', 4),
  falseNagaTurn: frames('dress/is-turn-light', 3),
};

// where the False Naga stands in the lake behind the paving, and what its waves leave on it
export const BOSS_WATER = [
  onIsland('wake', 'back', { frames: frames('dress/is-wake', 6), period: 8, foot: 136 }),
  onIsland('wetStone', 'road', {}),
  onIsland('deepLight', 'front', {
    frames: [...BURNS.falseNagaDeep, ...BURNS.falseNagaTurn],
    burns: BURNS,
    stones: 'dress/is-joins',
  }),
];

// the short piers under the two stones of the way the freed water lays; `pool` is the first column and
// the middle of the pool they stand in (np_zone_island_pedestals.py)
export const FOOTINGS = onIsland('footings', 'road', {
  frames: frames('dress/is-footing', 2),
  stones: frames('dress/is-laid', 2),
  pool: [200, 232],
  under: 16,
});

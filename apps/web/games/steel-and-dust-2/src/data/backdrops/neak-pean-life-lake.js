import { CAUSEWAY_LAKE } from './neak-pean-air-causeway-lake.js';
import { loops, movers } from './neak-pean-air-kit.js';
import { FAR_VISITOR, sunRoad, visitor } from './neak-pean-air-life.js';

// the shared life of the three scenes on the open lake; a `stir` box is [left, top, width, height] of
// a crown in its layer's picture

export const EDGE_LIFE = {
  layers: {
    'edge-grove': {
      stir: [
        [285, 38, 92, 62],
        [303, 116, 76, 72],
      ],
    },
    'edge-fields': { stir: [[136, 50, 162, 46]] },
  },
  // an egret comes down on the bank across the paddies, fishes there and goes out over the lake
  ambient: [
    movers(
      'back',
      visitor([-230, 96], [44, 130], [460, 58], { parallax: 0.6, start: 260, look: FAR_VISITOR }),
    ),
  ],
};

const still = (name, options = {}) => ({
  name,
  parallax: 0.03,
  anchor: 'zone',
  shiftX: -16,
  once: true,
  fade: true,
  ...options,
});

// the lake's ripples, running by with the raft (render/scene/gallop/lake-lanes.js)
const LANES = { kind: 'lakeLanes', name: 'gallop-lanes' };

export const GALLOP_LIFE = {
  // its clouds drift behind the glare and the far woods of its plate
  behindAll: [still('gallop-sky', { drift: 0.022 }), still('gallop-shore')],
  far: [LANES, loops('back', sunRoad(74, [99, 150], { count: 12, wide: 22, alpha: 0.6 }))],
};

// the island's crowns as it comes nearer: the great one left of the tower, the round one right of it
const ISLAND_CROWNS = {
  1: [446, 50, 36, 24],
  2: [430, 49, 54, 26],
  3: [434, 47, 52, 28],
  4: [428, 45, 56, 28],
  5: [426, 41, 58, 30],
  6: [420, 40, 62, 32],
  7: [416, 38, 66, 34],
};

const stirring = Object.entries(ISLAND_CROWNS).map(([step, box]) => [
  `cw-isle-${step}`,
  { stir: [box] },
]);

export const CAUSEWAY_PERCH = [313, 90];

export const CAUSEWAY_LIFE = {
  // a quiet lake: the temple's image stands in it, and the sun lies on it in one narrow path
  far: [
    loops('back', sunRoad(104, [100, 158], { count: 9, wide: 20, alpha: 0.55 })),
    ...CAUSEWAY_LAKE,
  ],
  layers: {
    ...Object.fromEntries(stirring),
  },
  // it lands on the highest stone of the drowned gallery
  ambient: [
    movers('back', visitor([-260, 74], CAUSEWAY_PERCH, [520, 40], { parallax: 0.6, start: 120 })),
  ],
};

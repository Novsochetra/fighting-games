import { CAUSEWAY_DRESS } from './27-banteay-chhmar-causeway-dress.js';
import { gridOf } from './27-banteay-chhmar-grid.js';
import { hideByMyna, SHEETED } from './27-banteay-chhmar-causeway-tells.js';

const { at, floors } = gridOf(8);

const LAKE_LEVEL = 0;
const MOAT_LEVEL = -12;
const DEEP = -16;
const ROAD = 64;
const FLAT = 8;
const ANKLES = 12;
const TERRACE = 56;

const STONE_BY_BRIDGE = 330;
const STONE_UNDER_CRANE = 974;

// open down to the foot of the screen, and nothing hangs in it
const ARCADE = [undefined, { bare: true }];

const GROUND = [
  // the old bank, undercut by the lake, and the washing place under it
  [-7, 40],
  [-6, 48],
  [-1, FLAT],
  // the shore's steps up between the two serpent heads
  [2, 16],
  [3, 32],
  [4, 40],
  [5, 48],
  [6, TERRACE],
  [9, ROAD],
  // the first break, its rubble a way down to the flat under the spillway
  [22, 32],
  [23, 16],
  [24, FLAT],
  // the paving that fell out of the road, a way back up through the hole it left
  [31, 16],
  [32, 24],
  [34, FLAT],
  // two broken courses the spillway's water runs down
  [40, 24],
  [41, 48],
  // the second break, one drowned pier in it
  [45, DEEP],
  [47, TERRACE],
  [50, DEEP],
  [52, TERRACE],
  // the water stair
  [63, 48],
  [64, 40],
  [66, 32],
  [67, 24],
  [69, 16],
  [70, 8],
];

export const LONG_CAUSEWAY = {
  label: 'The Long Causeway',
  scene: 'causeway',
  screens: 3,
  tiles: 'bc-cause',
  // loudest by the spillway and the broken courses
  ambience: {
    water: [
      [0, 0.35],
      [390, 0.75],
      [720, 0.8],
      [900, 0.4],
    ],
  },
  ground: floors({ from: 32, to: 1152 }, GROUND),
  flood: {
    look: 'causeway',
    glints: 'glints-pale',
    // the dry lake's bank stands against it, so it meets the road before it in a step
    still: true,
    floats: [[912, 'cz-raft', { sink: 5, bob: 1 }]],
    // once the last fight is over it sinks to the moat's height, so one level line runs under the quay
    levels: [LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL, MOAT_LEVEL],
    // what comes through the spillway lies ankle deep on the flat
    basins: [
      [at(-1), at(2), ANKLES],
      [at(24), at(40), ANKLES],
      [at(40), at(41), 28],
      [at(41), at(45), 52],
    ],
  },
  hollows: [
    // under each stands an arch of the dress
    [at(-6), at(-2), 32, ...ARCADE],
    [at(5), at(10), 32, ...ARCADE],
    [at(14), at(20), 40, ...ARCADE],
    [at(54), at(60), 40, ...ARCADE],
  ],
  platforms: [
    // the causeway's paving over the spillway, broken once
    { at: at(26), width: 96, top: ROAD, kind: 'tile', roof: true },
    { at: at(34), width: 96, top: TERRACE, kind: 'tile', roof: true },
    { at: at(53), width: 64, top: 96, kind: 'bcLookout64' },
  ],
  fallingPlanks: [[at(24), ROAD, null, 'boards']],
  covers: [
    [STONE_BY_BRIDGE, ...SHEETED],
    [STONE_UNDER_CRANE, ...SHEETED],
  ],
  breakables: [
    [at(12), 'jar'],
    [at(29), 'sack'],
    [at(36.5), 'jar', 'top'],
    [at(49), 'sack'],
    [at(55), 'sack', 'top'],
  ],
  crateAt: at(54),
  waves: [
    { ...hideByMyna(['knife', 'grunt', 'sling'], STONE_BY_BRIDGE), at: at(13) },
    { kinds: ['shield', 'assassin', 'sawyer', 'knife'], at: at(28) },
    { ...hideByMyna(['knife', 'crater', 'sling', 'crater'], STONE_UNDER_CRANE), at: at(56) },
  ],
  dress: CAUSEWAY_DRESS,
};

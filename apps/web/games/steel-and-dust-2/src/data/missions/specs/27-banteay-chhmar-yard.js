import { archOf } from '../hollow-shapes.js';
import { YARD_ENTRY_DRESS, YARD_EXIT, YARD_EXIT_DRESS } from './27-banteay-chhmar-exits.js';
import { gridOf } from './27-banteay-chhmar-grid.js';
import { hideInDusk } from './27-banteay-chhmar-tells.js';
import { YARD_DRESS } from './27-banteay-chhmar-yard-dress.js';

const { at, floors } = gridOf(4);

const SAND = 24;
const STACKS = 72;
const LANE = 16;
const PIT = -8;
const GANTRY = 32;

const SAND_HEAP = ['yd-hide-sand', { width: 56, height: 38 }];
const STACK = ['yd-hide-stack', { width: 54, height: 40 }];

const GROUND = [
  [7, SAND],
  // up onto the sorted stones, and sheer down into the lane between them
  [19, 40],
  [21, 56],
  [23, STACKS],
  [25, LANE],
  // the foot the crane stands on
  [32, 24],
  [34, LANE],
  // the wash pit, the deepest place of the yard
  [39, PIT],
  [46, GANTRY],
  // the foot of the heap, and the wheel hoist
  [59, 40],
  [65, GANTRY],
];

export const NUMBERING_YARD = {
  label: 'The Numbering Yard',
  scene: 'yard',
  screens: 3,
  tiles: 'bc-yard',
  // the wheel is heard from the planks on
  ambience: {
    water: [
      [330, 0.05],
      [600, 0.6],
      [740, 0.6],
      [960, 0.1],
    ],
    crickets: [
      [0, 0.35],
      [1152, 0.75],
    ],
  },
  ground: floors({ from: 32, to: 1152 }, GROUND),
  flood: { look: 'yard', still: true, basins: [[at(39), at(46), 0]] },
  hollows: [
    // the masons' cellar under the sand
    ...archOf(at(9), at(16), { spring: -8, crown: 8, floor: -24 }),
    // somebody's niche under the lane
    ...archOf(at(27), at(31), { spring: -8, crown: 0, floor: -24 }),
    // the bearers' dark under the gantry's floor
    ...archOf(at(48), at(57), { spring: 0, crown: 16, floor: -24 }),
  ],
  backs: [
    [at(9), at(16), 8, -24, 'bc-yard-back'],
    [at(27), at(31), 0, -24, 'bc-yard-back'],
    [at(48), at(57), 16, -24, 'bc-yard-back'],
  ],
  platforms: [
    { at: at(10), width: 80, top: 72, kind: 'bcShedRoof80' },
    { at: at(25), width: 112, top: STACKS, kind: 'bcStackWalk112', roof: true },
    { at: at(34), width: 96, top: 64, kind: 'bcStackWalk96', roof: true },
    { at: at(28), width: 48, top: 112, kind: 'bcRopeSlab48' },
  ],
  // nobody waits behind the stack in the lane
  covers: [
    [at(17), ...SAND_HEAP],
    [at(30) + 8, ...STACK],
    [at(60) + 2, ...STACK],
  ],
  breakables: [
    [at(20), 'basket'],
    [at(13), 'sack', 'top'],
    [at(27), 'jar'],
    [at(29) + 4, 'crate', 'top'],
    [at(36), 'sack'],
    [at(46) + 14, 'jar'],
  ],
  // slung from the gantry's first pulley
  swingBlocks: [[820, 'yd-swing']],
  crateAt: at(63),
  waves: [
    { ...hideInDusk(['sawyer', 'grunt', 'knife', 'sling'], at(17)), at: at(12) },
    { kinds: ['crater', 'assassin', 'bomber', 'sawyer'], at: at(28) },
    { ...hideInDusk(['assassin', 'crater', 'shield', 'sling'], at(60) + 2), at: at(51) },
  ],
  exit: YARD_EXIT,
  dress: [...YARD_ENTRY_DRESS, ...YARD_EXIT_DRESS, ...YARD_DRESS],
};

import {
  EAST_HEMS,
  EAST_RIM,
  RAVINE_ARCH,
  RAVINE_OUT,
  RIM_CAVE,
} from './22-sambor-prei-kuk-ravine-east.js';

// the brick yard on the west rim, where the raiders sort what they pull off the tower: the bricks
// kept back at its ends, so the raiders fight before the split tree's dark wood and their own timber
const BRICK_YARD = [
  [18, 'ra-split-tree', 'behind'],
  [41, 'hornbill-sit', 22],
  [8, 'ra-bricks'],
  [40, 'ra-wood'],
  [58, 'ra-grass-fan-sway'],
  [66, 'ra-ants'],
  [124, 'rd-roll'],
];

// the rim's broken lip and the ledge fallen from it, a stone come to rest there
const LEDGE = [
  [158, 'ra-stones-wedge'],
  [140, 'ra-grass-sway'],
  [172, 'ra-thorn-low-sway'],
  [149, 'ra-sand-24'],
];

// the cavern under the overhang: candles left for the tower, their light on its wall and floor, roots
// down from the rim
const CAVERN = [
  [232, 'ra-cavern', 'behind'],
  [297, 'ra-return', 'behind'],
  [176, 'ra-jamb'],
  [246, 'ra-pool'],
  [196, 'wall-root-d', 8],
  [262, 'wall-crack-b', 6],
  [236, 'wall-niche-ravine', 22],
  [204, 'hang-root', 'hang'],
  [252, 'hang-creep', 'hang'],
  [226, 'hang-root', 'hang'],
  [246, 'ra-candles'],
  [186, 'frog'],
  [181, 'ra-sand-32'],
];

// the overhang's top, and the lip the tower leans out from
const OVERHANG = [
  [184, 'ra-grass-tall-sway', 'top'],
  [206, 'ra-thorn-low-b-sway', 'top'],
  [282, 'hang-root', 'hang'],
  [293, 'ra-sand-40'],
];

// the bed under the tower's fall: boulders off the rims, dry stones, the raiders' timber
const BED = [
  [300, 'ra-cast-tower'],
  [304, 'ra-thorn-low-sway'],
  [362, 'ra-branch'],
  [374, 'butterfly-pale', 30],
];

// the rock stack, its faces cracked and rooted, a tree of old nests on its crown, boulders that are
// the steps onto it
const STACK = [
  [448, 'ra-cast-crown'],
  [464, 'ra-cast-tree'],
  [446, 'tree-nests', 'top'],
  // the split rock its crown rests on
  [447, 'ra-split-b', -58],
  [378, 'ra-stone'],
  [383, 'ra-monitor', 16],
  [404, 'wall-crack-b', -44],
  [424, 'ra-seep-b', -36],
  [468, 'wall-root-d', -44],
  [438, 'wall-fern-b', -26],
  [408, 'ra-grass-b-sway', 'top'],
  [426, 'ra-thorn-low-sway', 'top'],
  [452, 'gecko', -30],
];

// the dry wash under the rope bridge, where the rains pool for a month
const WASH = [
  [502, 'ra-stones-flat'],
  [508, 'ra-wash'],
  [485, 'ra-sand-40'],
  [500, 'dragonfly', 10],
  [522, 'butterfly', 32],
  [546, 'ra-snake', -2],
];

// the west rim's face, on the road in and under the brick yard: a cleft with a monitor's den, a hollow the
// rains cut with candles left in it, and between them the faults, split blocks and a ledge that break its
// courses
const WEST_FACE = [
  [-126, 'ra-fault-a', -60],
  [-88, 'ra-den', 'behind', -49],
  [-88, 'ra-den-monitor', -68],
  [-27, 'ra-split-a', -58],
  [8, 'ra-ledge-a', -46],
  [10, 'ra-grass', -20],
  [30, 'ra-seep-a', -48],
  [44, 'ra-split-b', -66],
  [72, 'hang-root', 'hang'],
  [88, 'candle', -56],
  [97, 'candle', -56],
  [110, 'hang-creep', 'hang'],
  [113, 'mo-pot', -56],
  [96, 'ra-hollow-wide', 'behind', -56],
  [134, 'ra-fault-b', -72],
];

// the overhang's straw over the cavern's mouth, and its floor's
const WEST_HEMS = [
  [288, 'ra-hem-r-a', 24],
  [287, 'ra-hem-r-b', -24],
];

export const RAVINE_DRESS = [
  ...WEST_FACE,
  ...BRICK_YARD,
  ...LEDGE,
  ...CAVERN,
  ...OVERHANG,
  ...BED,
  ...STACK,
  ...WASH,
  ...RIM_CAVE,
  ...EAST_RIM,
  ...RAVINE_ARCH,
  ...RAVINE_OUT,
  ...WEST_HEMS,
  ...EAST_HEMS,
];

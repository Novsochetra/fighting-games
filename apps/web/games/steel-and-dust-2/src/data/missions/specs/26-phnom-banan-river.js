import { BRIDGE_APPROACH } from './26-phnom-banan-bridge-dress.js';
import { gridOf } from './26-phnom-banan-grid.js';
import { RIVER_BED, RIVER_DRESS, RIVER_FLOATS } from './26-phnom-banan-river-dress.js';
import { cover, hide } from './26-phnom-banan-tells.js';

const { at, floors, spans } = gridOf(4);

const RIVER_LEVEL = -12;

const GROUND = [
  // the sand bar's back, the beached boat on it
  [3, 8],
  [6, 16],
  // the creek's bed, and its clay treads out
  [14, -8],
  [20, 8],
  [21, 16],
  [22, 24],
  [24, 32],
  // the terrace's far lip, and down to the old culvert
  [36, 40],
  [37, 24],
  [38, 8],
  [45, 24],
  // treads up to the mound the rain tree stands on, the toll camp in its shade
  [46, 48],
  [48, 56],
  // the lookout's knoll, and the head of the bridge
  [58, 64],
  [63, 48],
];

// from block to block, and how high
const HOLLOWS = [
  // the terrace over its undercut cliff
  [28, 34, 16],
  // the cave under the rain tree's roots
  [49, 55, 24],
  // the arch the river has cut through
  [58, 61, 32],
  // the bridge's first span
  [67, 72, 40],
  // and on to where the bridge's own road takes it up, half way to its zone
  [73, 78, 48],
  [79, 86, 48],
];

const SCREEN_FOOT = -32;

export const RIVERBANK = {
  label: 'The Riverbank',
  scene: 'river',
  screens: 3,
  tiles: 'pb-shore',
  materials: [[at(67), at(86), 'pb-bridge']],
  ambience: { water: 0.35 },
  ground: floors({ from: 0, to: 1152 }, GROUND),
  flood: {
    levels: [RIVER_LEVEL, RIVER_LEVEL, RIVER_LEVEL, RIVER_LEVEL],
    look: 'river',
    drowned: RIVER_BED,
    // ankle water in the creek, and running out of the culvert
    basins: [
      [at(14), at(20), -4],
      [at(38), at(45), 12],
    ],
    floats: RIVER_FLOATS,
  },
  hollows: spans(HOLLOWS),
  backs: [
    [at(28) - 4, at(34) + 4, 24, SCREEN_FOOT, 'pb-shore-cave'],
    // out to the stage's own posts, which hide where it ends
    [at(37), at(46), 56, -16, 'pb-shore-culvert'],
    [at(49) - 4, at(55) + 4, 32, SCREEN_FOOT, 'pb-shore-den'],
  ],
  platforms: [
    // the fallen palm over the creek
    { at: at(13), width: 160, top: 40, kind: 'pbPalm160', roof: true },
    // the slinger's bamboo perch
    { at: at(29), width: 48, top: 80, kind: 'pbRiverPerch48' },
    // the raiders' loading stage on its posts, over the culvert
    { at: at(37), width: 144, top: 64, kind: 'pbRiverStage144', roof: true },
    // the lookout that watches the bridge
    { at: at(63) + 4, width: 48, top: 96, kind: 'pbRiverPerch48' },
  ],
  covers: [cover(at(9), 'boat'), cover(at(34), 'bamboo'), cover(at(60) + 8, 'oxCart')],
  breakables: [
    [at(5), 'basket'],
    [at(18) + 6, 'basket'],
    [at(31), 'jar'],
    [at(41), 'crate'],
    [at(44) + 8, 'basket', 'top'],
    [at(57), 'jar'],
    [at(64) + 8, 'crate'],
  ],
  kegs: [at(52) - 4],
  waves: [
    { kinds: ['grunt', 'knife', 'sling'], at: at(10) },
    { ...hide(['assassin', 'scrapper', 'sling', 'knife'], at(34)), at: at(29) },
    { kinds: ['shield', 'jackal', 'bomber', 'grunt'], at: at(56) },
  ],
  dress: [...RIVER_DRESS, ...BRIDGE_APPROACH],
};

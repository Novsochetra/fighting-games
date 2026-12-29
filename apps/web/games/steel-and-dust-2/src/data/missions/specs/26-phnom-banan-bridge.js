import { berthIn } from '../ambushes.js';
import { BRIDGE_DRESS, BRIDGE_FLOATS } from './26-phnom-banan-bridge-dress.js';
import { gridOf } from './26-phnom-banan-grid.js';
import { cover, hide } from './26-phnom-banan-tells.js';

const { at, floors, spans } = gridOf(8);

const RIVER_LEVEL = -12;

const GROUND = [
  // the long spans rise a tread over the boats' way through
  [-19, 56],
  [-4, 48],
  // the sunk length under the sagging span, and the landing under the fishermen's stage
  [7, 8],
  [15, 16],
  // treads up to where the stage steps down
  [27, 24],
  [28, 32],
  [29, 40],
  // the low span, almost at the water
  [32, 32],
  [33, 24],
  // the last stub, over the pulled-down span, and the far bank
  [47, 40],
  [55, 24],
  [56, 16],
  [57, 8],
  [58, 0],
];

// every deck is eight rows of bamboo with the open air under it: what stands between two hollows is
// a pair of poles in the river
const HOLLOWS = [
  [-18, -13, 48],
  [-12, -5, 48],
  [-4, 1, 40],
  [2, 6, 40],
  [7, 10, 0],
  [11, 14, 0],
  [15, 20, 8],
  [21, 26, 8],
  [27, 28, 16],
  [28, 29, 24],
  [30, 32, 32],
  [32, 33, 24],
  [34, 40, 16],
  [48, 50, 32],
  [51, 54, 32],
];

export const SANGKER_BRIDGE = {
  label: 'The Sangker Bridge',
  scene: 'bridge',
  screens: 2.5,
  tiles: 'pb-bridge',
  materials: [[at(55), at(78), 'pb-shore']],
  ambience: { water: 0.45, wind: 0.35 },
  ground: floors({ from: 48, to: 960 }, GROUND),
  flood: {
    levels: [RIVER_LEVEL, RIVER_LEVEL, RIVER_LEVEL, RIVER_LEVEL],
    look: 'bridge',
    floats: BRIDGE_FLOATS,
  },
  moats: [[at(41), at(47), 'air']],
  hollows: spans(HOLLOWS),
  platforms: [
    // the fishermen's stage and the roof of its house
    { at: at(15), width: 192, top: 64, kind: 'brStage192', roof: true },
    { at: at(18), width: 96, top: 112, kind: 'brRidge96' },
    // over the pulled-down span: a raft below, planks on ropes above
    { at: at(42), width: 64, top: RIVER_LEVEL + 20, kind: 'brRaft64', floats: 20 },
    { at: at(41), width: 96, top: 56, kind: 'brRopeWalk96', roof: true },
  ],
  // the sagging span, two lengths of it
  fallingPlanks: [
    [at(9), 48, undefined, 'span'],
    [at(13), 48, undefined, 'span'],
  ],
  covers: [cover(at(30), 'fishBaskets'), cover(at(49), 'bamboo')],
  breakables: [
    [at(12), 'jar'],
    [at(24), 'crate'],
    [at(39), 'jar'],
    [at(53), 'crate'],
  ],
  waves: [
    { kinds: ['knife', 'scrapper', 'sling', 'jackal'], at: at(20) },
    // two boats come up the river and lie alongside the low span
    { ...berthIn(['grunt', 'knife', 'jackal', 'bomber'], [at(37), at(30) + 8]), at: at(33) },
    { ...hide(['assassin', 'shield', 'sling', 'knife'], at(49)), at: at(51) },
  ],
  dress: BRIDGE_DRESS,
};

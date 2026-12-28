import { archOf } from '../hollow-shapes.js';
import { BARAY_DRESS, BARAY_LIGHTS } from './27-banteay-chhmar-baray-dress.js';
import { gridOf } from './27-banteay-chhmar-grid.js';
import { cover, hideByDay } from './27-banteay-chhmar-tells.js';

const { at, floors } = gridOf(4);

const TERRACE = 40;
const BANK = 48;
const BED = 0;
const CHANNEL = -16;
// the racing boat's keel and the culvert's roof beside it, one level walk
const LEDGE = 40;
const VILLAGE = 64;
const STREAM = 8;
const FORD = 8;

const GROUND = [
  // up the end of the old east bank, and down its lake side
  [0, 8],
  [1, 16],
  [2, 32],
  [4, BANK],
  [11, 32],
  [12, 16],
  [13, BED],
  // the old channel, under the racing boat laid over it and on into the culvert under the dike's foot
  [22, CHANNEL],
  // the treads out of it, where the canal comes down
  [31, BED],
  [32, 32],
  [33, VILLAGE],
  // the arch road under the timber bridge, and the treads out of it
  [41, STREAM],
  [46, 32],
  [47, 56],
  [48, VILLAGE],
  // down off the dike to the head of the ford
  [51, BANK],
  [54, 32],
  [64, FORD],
  [71, 32],
];

export const DRY_BARAY = {
  label: 'The Dry Baray',
  scene: 'baray',
  screens: 3,
  tiles: 'bc-baray',
  // the lake bed is pale cracked clay
  materials: [[at(13), at(28), 'bc-bed']],
  // the culvert's spout, the stream under the bridge and the drain under the ford are each heard as one comes to them
  ambience: {
    water: [
      [100, 0.05],
      [420, 0.17],
      [520, 0.17],
      [620, 0.08],
      [710, 0.12],
      [820, 0.08],
      [940, 0.18],
      [1152, 0.12],
    ],
  },
  ground: floors({ from: 0, to: 1152 }, GROUND),
  flood: {
    look: 'baray',
    still: true,
    // what the dry season left: a thread in the channel, the stream under the bridge, the ford
    basins: [
      [at(22), at(31), CHANNEL + 4],
      [at(41), at(46), STREAM + 4],
      [at(64), at(71), FORD + 10],
    ],
  },
  hollows: [
    // the old outlet through the bank
    ...archOf(at(5), at(10), { spring: 16, crown: 32, floor: CHANNEL }),
    // the raiders' store under the village
    ...archOf(at(35), at(40), { spring: 32, crown: 48, floor: 8 }),
    // a lintel of the old temple in the earth under the silks
    ...archOf(at(49), at(53), { spring: 8, crown: 24, floor: CHANNEL }),
    // the feeder canal's drain, under the head of the ford
    ...archOf(at(56), at(61), { spring: 0, crown: 16, floor: -32 }),
  ],
  blocks: [
    [at(28), at(29), LEDGE, 32],
    [at(29), at(30), LEDGE, 24],
    [at(30), at(31), LEDGE, 32],
  ],
  backs: [
    // the bank goes on behind the road, a terrace to climb
    [at(-12), at(-10), 16, BED],
    [at(-10), at(-8), 32, BED],
    [at(-8), at(3), TERRACE, BED],
    [at(5), at(10), 32, CHANNEL, 'bc-baray-back'],
    [at(28), at(33), LEDGE, CHANNEL, 'bc-baray-back'],
    [at(35), at(40), 48, 8, 'bc-baray-back'],
    [at(49), at(53), 24, CHANNEL, 'bc-baray-back'],
    [at(56), at(61), 16, -32, 'bc-baray-back'],
  ],
  platforms: [
    { at: at(-10), width: 32, top: 32, kind: 'tile', bare: true },
    { at: at(-8), width: 176, top: TERRACE, kind: 'tile', bare: true },
    { at: at(22), width: 96, top: LEDGE, kind: 'bcRacingHull96', roof: true },
    { at: at(28), width: 48, top: LEDGE, kind: 'tile', bare: true, roof: true },
    { at: at(35), width: 80, top: 104, kind: 'bcBarnFloor80' },
    { at: at(41), width: 96, top: VILLAGE, kind: 'bcTrestle96', roof: true },
    // the ox cart sunk in the ford, and the boards from its tail to the far bank, which give way
    { at: at(64), width: 64, top: 40, kind: 'bcSunkCart64', roof: true },
  ],
  fallingPlanks: [[at(70), 40]],
  covers: [cover(at(18), 'boat'), cover(at(61), 'cart')],
  breakables: [
    [at(-4), 'jar', 'top'],
    [at(25), 'basket', 'top'],
    [at(30), 'jar', 'top'],
    [at(38), 'sack', 'top'],
    [at(43), 'jar'],
    [at(60), 'sack'],
  ],
  crateAt: at(40),
  waves: [
    { ...hideByDay(['grunt', 'knife', 'grunt'], at(18)), at: at(15) },
    { kinds: ['knife', 'sling', 'grunt', 'assassin'], at: at(36) },
    { ...hideByDay(['shield', 'grunt', 'bomber', 'knife'], at(61)), at: at(58) },
  ],
  dress: BARAY_DRESS,
  lights: BARAY_LIGHTS,
};

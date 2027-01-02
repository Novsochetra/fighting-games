import { ARENA_LEDGES } from '../../backdrops/tonle-sap-pool-places.js';
import { designOf, riseOf } from './13-tonle-sap-design.js';

// the whole way in from the wreck lies before the boss's screen, and the door's bank past it
const ROAD = 576;
const PAST = 123;
const { at, floors, hollows, gaps, highWays, boards } = designOf(-ROAD);

const placed = (pieces) => pieces.map(([x, ...rest]) => [at(x), ...rest]);

const GROUND = [
  [128, 176],
  // the fin that lies in the water, its turbine and its wing
  [206, 184],
  [272, 192],
  // the islet, the boat on its plate, and the bank the dock is built from
  [336, 176],
  [416, 192],
  [544, 176],
];

const PAINTED = [
  [176, 272, 184],
  [272, 336, 192],
  [416, 544, 192],
  [608, 928, 176],
];

const FIN = [
  [206, 66, 182],
  [262, 54, 193],
];

const LEDGES = [[340, 166, 126], ...ARENA_LEDGES.map(({ plate }) => plate)];

const ABOVE_THE_SCREEN = 216;
// the last of the wreck's roof, broken off in steps over the open water, and what it goes on from
const BLOCKS = [
  [at(-16), at(0), ABOVE_THE_SCREEN, riseOf(40)],
  [at(0), at(16), ABOVE_THE_SCREEN, riseOf(24)],
  [at(16), at(32), ABOVE_THE_SCREEN, riseOf(16)],
];

const DRESS = [
  [117.5, 'ts-pool-heap'],
  [154, 'ts-pool-reeds'],
  [423.5, 'ts-pool-ledge-left', 16],
  [396, 'ts-pool-reeds-low'],
  [564, 'ts-pool-reeds-low'],
];

export const CRASH_POOL = {
  boss: 'pressureKing',
  label: 'The Crash Pool',
  scene: 'pool',
  road: ROAD,
  sceneFrom: -ROAD,
  roadPast: PAST,
  tiles: 'ts-hull-pool',
  ground: floors({ from: -ROAD, to: at(1180), row: 160 }, GROUND),
  hollows: hollows(PAINTED),
  blocks: BLOCKS,
  moats: gaps([
    [176, 206],
    [316, 336],
  ]),
  platforms: [...boards(FIN), ...highWays(LEDGES)],
  crate: at(156),
  crateKind: 'shipBox',
  breakables: [
    [at(366), 'shipCanister'],
    [at(558), 'shipTank'],
  ],
  dress: placed(DRESS),
};

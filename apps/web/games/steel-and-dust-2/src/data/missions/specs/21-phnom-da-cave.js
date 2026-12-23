import { hideIn, surfaceIn } from '../ambushes.js';
import { CAVE_DRESS } from './21-phnom-da-cave-dress.js';
import { CAVE_HOLLOWS, CAVE_ROOF } from './21-phnom-da-cave-rock.js';
import { CAVE_EXIT } from './21-phnom-da-exits.js';
import { gridOf } from './21-phnom-da-grid.js';

const { at, floors } = gridOf(4);

// at the camp a gecko sits on the stalagmites, his eyes catch the fire behind them, and it runs
const GECKO_TELL = {
  sprite: 'cave-lizard',
  period: 64,
  twitch: 10,
  glintRange: 110,
  burst: 'grit',
  flush: 'cave-gecko',
  flushTicks: 4,
  flushRise: 1.6,
  flees: true,
};

// a rat sits on the sledge's stone, and is off before the raider under it leaps
const RAT_TELL = {
  sprite: 'cave-rat',
  period: 130,
  twitch: 12,
  glintRange: 120,
  burst: 'grit',
  flush: 'cave-rat-off',
  flushTicks: 5,
  flushRise: -1.3,
  flees: true,
};

export const THE_CAVE = {
  label: 'The Cave',
  scene: 'cave',
  screens: 3,
  tiles: 'pd-cave',
  // the ration crate waits on the high rock before the great chamber's fights, not by the cell
  crateAt: at(51) + 8,
  ambience: {
    cave: 1,
    echo: 0.4,
    calls: { bats: 14 },
    water: [
      [600, 0.3],
      [860, 0.7],
    ],
  },
  ground: floors({ from: 48, to: 1152 }, [
    [7, 32],
    [14, 48],
    [16, 0],
    [23, 16],
    [24, 32],
    [25, 48],
    [36, 32],
    [38, 16],
    [39, 8],
    [42, 24],
    [43, 40],
    [46, 64],
    [50, 80],
    [54, 48],
    [61, 64],
    [71, 200],
  ]),
  // dry rock where no water runs (the landing under the hole, the camp, the cell's floor, the hoist's)
  // and mud where the last flood stood: the sump and the ledge over the lake
  materials: [
    [at(-9), at(14), 'pd-cave-rock'],
    [at(16), at(23), 'pd-cave-silt'],
    [at(25), at(36), 'pd-cave-rock'],
    [at(56), at(61), 'pd-cave-silt'],
    [at(61), at(71), 'pd-cave-rock'],
  ],
  // the hoist's shaft goes on down behind it to the floor, the wall it rides up against
  backs: [[at(60), at(71), 216, 64]],
  moats: [[at(54), at(56), 'air']],
  hollows: CAVE_HOLLOWS,
  flood: {
    levels: [-12, 4, 12, 24, 40],
    floats: [[at(51), 'cave-boat', { sink: 4, bob: 2 }]],
  },
  dress: CAVE_DRESS,
  platforms: [
    { at: at(18), width: 80, top: 64, kind: 'tile', bare: true, roof: true },
    { at: at(23), width: 48, top: 96, kind: 'tile', depth: 16 },
    { at: at(46), width: 48, top: 112, kind: 'tile', depth: 16 },
    // the raiders' perch by the hoist, a recess of the right wall
    { at: at(68), width: 48, top: 112, kind: 'tile', depth: 16 },
  ],
  blocks: CAVE_ROOF,
  // the gecko clings to the body of the tallest stalagmite
  covers: [
    [at(9), 'cave-stalagmites', { width: 51, height: 52, tuft: [1, 14] }],
    [at(58) + 8, 'cave-sledge', { width: 72, height: 37 }],
  ],
  breakables: [
    [at(19) + 14, 'raftCrate'],
    [at(44) + 10, 'jarRack'],
  ],
  waves: [
    {
      ...hideIn(['assassin', 'knife', 'sling'], { cover: at(9), tell: GECKO_TELL }),
      at: at(10),
    },
    { ...surfaceIn(['diver', 'shield', 'bomber', 'diver'], [at(22) + 8, at(28)]), at: at(30) },
    {
      ...hideIn(['assassin', 'jackal', 'sling'], { cover: at(58) + 8, tell: RAT_TELL }),
      // on the hoist's deck: the sledge's ledge is too short a floor for a whole wave
      at: at(62) + 8,
      from: 'left',
    },
    // the last up out of the lake under the chamber floor, round him, as the Oar Brute comes on
    {
      ...surfaceIn(['diver', 'oarsman', 'diver'], [at(57) + 8, at(63) + 8]),
      at: at(63),
      from: 'left',
    },
  ],
  exit: CAVE_EXIT,
};

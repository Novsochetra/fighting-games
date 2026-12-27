import { surfaceIn } from '../ambushes.js';
import { EDGE_DRESS, EDGE_FLOATS } from './25-neak-pean-edge-dress.js';
import { EDGE_LIGHTS } from './25-neak-pean-edge-lights.js';
import { gridOf } from './25-neak-pean-grid.js';
import { cover, hide } from './25-neak-pean-tells.js';

const { at, floors } = gridOf(4);

const LAKE_LEVEL = -12;

const GROUND = [
  // the worn stair up the dyke, and its top
  [1, 8],
  [2, 16],
  [3, 24],
  [4, 32],
  [5, 40],
  [6, 48],
  // the sluice head's sill, its broken channel, and the treads out of it
  [18, 56],
  [22, 16],
  [24, 0],
  [28, 16],
  [29, 32],
  [30, 48],
  // the second bank, one level top from its steps to the stones the great tree's roots end in
  [31, 64],
  // a pool under it, then the reed terrace and its long basin
  [43, 24],
  [45, 16],
  // the laterite landing the pavilion stands on, and the steps down to the jetty
  [52, 24],
  [53, 32],
  [61, 24],
  [62, 16],
  [63, 8],
  [64, 0],
];

// the sluice's two pillars, where the channel between them begins and ends
const PILLARS = [364, 428];

const HOLLOWS = [
  // the old culvert under the dyke
  [at(9), at(16), 32],
  // the two caves washed out from under the tree, and the painted pier between them
  [at(31), at(40), 48],
  // the landing on its piers, and the jetty, a picture of its own
  [at(54), at(57), 16],
  [at(58), at(60), 16],
  [at(64), at(71), 0],
];

export const BARAYS_EDGE = {
  label: "Baray's Edge",
  scene: 'edge',
  screens: 3,
  keepsIn: [60, 60],
  tiles: 'np-dyke',
  ambience: {
    water: 0.25,
    insects: 0.1,
    // in the reeds of the terrace
    frogs: [
      [560, 0.04],
      [760, 0.18],
    ],
    calls: { bell: 26 },
  },
  ground: floors({ from: 0, to: 1152 }, GROUND),
  flood: {
    look: 'edge',
    floats: EDGE_FLOATS,
    levels: [LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL],
    // water at four heights: the channel holds the sluice's fall, and the pool under the bank spills
    // into the long basin; both and their falls are one picture of the dressing
    basins: [
      // from the face of the one pillar to that of the other
      [PILLARS[0], PILLARS[1], 4, { falls: false }],
      [at(43) + 8, at(45), 26, { falls: false, back: false }],
      [at(45) + 9, at(52) - 9, 18, { falls: false, back: false }],
    ],
  },
  hollows: HOLLOWS,
  platforms: [
    { at: at(20) + 8, width: 128, top: 80, kind: 'npEdgeSluice128' },
    { at: at(22), width: 112, top: 48, kind: 'npEdgeBridge112', roof: true },
    { at: at(46), width: 96, top: 64, kind: 'npEdgeHut96', roof: true },
    // the stilt walk off the landing, broken in its middle
    { at: at(60) + 2, width: 80, top: 48, kind: 'npEdgeWalk80' },
    { at: at(66), width: 56, top: 48, kind: 'npEdgeWalk56' },
  ],
  covers: [cover(at(7), 'jars'), cover(at(40) + 8, 'dugout'), cover(at(69) + 12, 'stores')],
  breakables: [
    [at(-3), 'jar'],
    [at(12), 'basket'],
    // its whole foot on the landing's turf, clear of the step up to it
    [at(53) + 12, 'sack'],
    // on the stilt walk, for who takes the way over the landing
    [at(61) + 6, 'jar', 'top'],
  ],
  waves: [
    // the first of the river crew: up the road, and out of the reeds of the broken channel
    { ...surfaceIn(['poler', 'diver', 'poler'], [at(24) + 8, at(26)]), from: 'right', at: at(13) },
    // the Prow Bearer by himself, on the bank over the channel the hero climbs out of
    { kinds: ['prow'], from: 'right', at: at(25), alone: true, braces: 120 },
    { ...hide(['diver', 'oarsman', 'poler'], at(40) + 8), at: at(36) + 8 },
    // a hero runs on for ten blocks before they are there: this leaves him room before the wall
    { ...surfaceIn(['diver', 'oarsman', 'diver', 'poler'], [at(61), at(66)]), at: at(50) },
  ],
  dress: EDGE_DRESS,
  lights: EDGE_LIGHTS,
};

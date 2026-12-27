import { surfaceIn } from '../ambushes.js';
import { CAUSEWAY_BAYS } from './25-neak-pean-causeway-bays.js';
import { CAUSEWAY_DRESS } from './25-neak-pean-causeway-dress.js';
import { gridOf } from './25-neak-pean-grid.js';
import { FROG_TELL, hide } from './25-neak-pean-tells.js';

const { at, floors } = gridOf(12);

// the water stands higher behind the weir than the lake before it
const WATER = 12;
const LAKE_LEVEL = -12;

const GROUND = [
  // the landing is broken: a slab stands up, and a gap the lake has got into
  [-4, 8],
  [-3, 0],
  [-2, -16],
  [0, 0],
  // the stair up the weir's head, its mouths in the wall under it, and the quay behind
  [1, 8],
  [2, 16],
  [3, 24],
  [4, 40],
  [5, 56],
  [9, 48],
  // sunken steps under the stepping pillars, to wade over
  [19, 24],
  [20, 0],
  [28, 24],
  [29, 48],
  // the standing span
  [30, 64],
  // the drowned embankment under the boardwalk, and the treads out of it
  [43, 8],
  [52, 24],
  [53, 32],
  // the raiders' quay, higher over their boat house
  [54, 48],
  [58, 56],
  [67, 48],
];

export const DROWNED_CAUSEWAY = {
  label: 'Drowned Causeway',
  scene: 'causeway',
  screens: 3,
  // before the last gap, or the ones on the far bank would be out of a hero's reach
  keepsIn: [60, 92],
  tiles: 'np-causeway',
  ambience: { water: 0.35, insects: 0.06, calls: { creak: 18 } },
  ground: floors({ from: 0, to: 1152 }, GROUND),
  moats: [[at(66), at(68), 'air']],
  // up on the weir's level head: Balaha kneels before the stair
  crate: at(7) + 10,
  flood: {
    levels: [WATER, WATER, WATER, WATER, WATER],
    // the second wave comes as he stands on a pillar: the sunken steps under it are no floor to keep dry
    floors: [48, 64, 64, 56],
    basins: [[at(-10), at(9), LAKE_LEVEL, { look: 'gallop', over: true }]],
  },
  hollows: CAUSEWAY_BAYS,
  platforms: [
    // the stepping pillars, painted whole down to their feet
    { at: at(21), width: 32, top: 48, kind: 'tile', roof: true, bare: true },
    { at: at(25), width: 48, top: 64, kind: 'tile', roof: true, bare: true },
    // the raiders' lookout on the second pillar, clear of the great arch
    { at: at(25), width: 48, top: 112, kind: 'cwLookout48' },
    // their boardwalk with the planks that fall between its two halves
    { at: at(43), width: 48, top: 64, kind: 'cwWalk48High', roof: true },
    { at: at(50), width: 32, top: 64, kind: 'cwWalk32High', roof: true },
    // the rope ferry's raft
    { at: at(66), width: 32, top: WATER + 8, kind: 'cwFerry32', floats: 8 },
  ],
  fallingPlanks: [[at(48), 64]],
  covers: [
    [at(12) + 8, 'cw-poles', { width: 70, height: 35 }],
    [at(32) + 4, 'cw-lintel', { width: 70, height: 29 }],
    // midway between the crane's foot and the quay's end; a frog sits on it, where a bird would be one thing too many
    [at(63) + 4, 'cw-sledge', { width: 52, height: 40, tuft: [-12, 1] }],
  ],
  breakables: [
    // each by a bigger thing, so that the paving between two groups lies bare
    [at(9) + 10, 'jar'],
    [at(35) - 2, 'sack'],
    [at(47), 'openCrate'],
    [at(57), 'crate'],
  ],
  waves: [
    { ...surfaceIn(['diver', 'poler', 'diver'], [at(12) - 4, at(16)]), from: 'right', at: at(9) },
    // one alone, as he comes over the stepping pillars
    { ...hide(['poler'], at(32) + 4), at: at(27) },
    { kinds: ['oarsman', 'prow', 'bomber', 'poler'], at: at(36) },
    { ...hide(['diver', 'oarsman', 'poler', 'diver'], at(63) + 4, FROG_TELL), at: at(61) },
  ],
  dress: CAUSEWAY_DRESS,
};

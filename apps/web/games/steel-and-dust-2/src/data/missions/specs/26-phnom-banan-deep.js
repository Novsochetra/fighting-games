import { DEEP_DRESS } from './26-phnom-banan-deep-dress.js';
import { DEEP_ROOF } from './26-phnom-banan-deep-roof.js';
import { DEEP_EXIT } from './26-phnom-banan-exits.js';
import { gridOf } from './26-phnom-banan-grid.js';
import { DEEP_FIRES, DEEP_STREAM } from './26-phnom-banan-stream.js';
import { cover, hide } from './26-phnom-banan-tells.js';

const { at, floors, spans } = gridOf(4);

const RIVER_LEVEL = -8;

const GROUND = [
  // up a slope of rubble, then off its brow onto the low boardwalk over the dark water
  [6, 24],
  [7, 32],
  [8, 40],
  [10, 16],
  [17, 32],
  // past the raft, the great undercut rock: its brow, the fighting floor, the mound of the roost
  [26, 24],
  [28, 48],
  [31, 40],
  [38, 56],
  [42, 40],
  // the low passage between the crystals, and the mine camp
  [45, 8],
  [50, 32],
  [57, 40],
  [59, 48],
];

const HOLLOWS = [
  // the boardwalk stands on posts
  [10, 17, 8],
  // the rock leans out over the water, and has one low arch through it
  [28, 33, 24],
  [37, 41, 24],
  // the diggers' old drift under the camp
  [51, 56, 16],
];

export const THE_DEEP = {
  label: 'The Deep',
  scene: 'deep',
  screens: 3,
  tiles: 'pb-deep',
  ambience: { cave: 0.9, water: 0.35 },
  ground: floors({ from: 16, to: 1152 }, GROUND),
  flood: {
    levels: [RIVER_LEVEL, RIVER_LEVEL, RIVER_LEVEL, RIVER_LEVEL],
    look: 'deep',
    glints: 'glints-pale',
    shade: 0.1,
  },
  // the broken boardwalk
  moats: [[at(20), at(26), 'air']],
  hollows: spans(HOLLOWS),
  blocks: DEEP_ROOF,
  platforms: [
    { at: at(9), width: 128, top: 72, kind: 'pbDeepWalk128' },
    { at: at(21) + 8, width: 64, top: RIVER_LEVEL + 16, kind: 'pbDeepFloat64', floats: 16 },
    // hung over the low passage, and the mine camp's upper deck
    { at: at(44), width: 112, top: 72, kind: 'pbDeepHung112', roof: true },
    { at: at(60), width: 96, top: 96, kind: 'pbDeepCamp96' },
  ],
  covers: [cover(at(36), 'deepTubs'), cover(at(43), 'deepSacks'), cover(at(55) + 6, 'deepCart')],
  breakables: [
    [at(9), 'sack'],
    [at(13), 'crate', 'top'],
    [at(19) + 8, 'jar'],
    [at(40), 'sack'],
    [at(62), 'jar', 'top'],
  ],
  // a tub of guano on its rope over the island: one blow brings it down
  timberProps: [{ at: at(33) + 8 }],
  waves: [
    { kinds: ['smoker', 'jackal', 'hanger', 'shield'], at: at(13) },
    { ...hide(['assassin', 'gongman', 'jackal', 'sling'], at(43)), at: at(39) },
    { kinds: ['juggernaut', 'gongman', 'hanger', 'smoker'], at: at(63) },
  ],
  batStream: DEEP_STREAM,
  fires: DEEP_FIRES,
  exit: DEEP_EXIT,
  dress: DEEP_DRESS,
};

import { overAir } from './16-preah-vihear-air.js';
import { tufts } from './16-preah-vihear-life.js';

// what is laid on the terraces' bodies, below their walk line (a negative raise sinks a piece
// that far under the surface): a buttress every eight blocks, carved blocks in the second course,
// brazier niches in the faces of terraces A and B, roots hanging from the first joint, dry tufts,
// and sand drifted at the foot of each flight
const sunk = (depth, name, offsets) => offsets.map((offset) => [offset, name, -depth]);

const TERRACE_BODY = [
  // each buttress runs from the first joint down to the screen's foot and no further
  [361, 'stairs-buttress-48', -64],
  [505, 'stairs-buttress-48', -64],
  [649, 'stairs-buttress-64', -80],
  [777, 'stairs-buttress-64', -80],
  [1081, 'stairs-buttress-80', -96],
  [1209, 'stairs-buttress-64', -80],
  [1337, 'stairs-buttress-64', -80],
  [1465, 'stairs-buttress-64', -80],
  [1593, 'stairs-buttress-64', -80],
  ...sunk(48, 'stairs-rosette', [312, 552, 792, 1160, 1400]),
  ...sunk(48, 'stairs-lotus', [424, 696, 1000, 1272, 1520]),
  ...sunk(40, 'stairs-niche', [492, 624, 752]),
  ...sunk(26, 'stairs-roots', [330, 470, 600, 720, 1020, 1180, 1330, 1490]),
  ...sunk(14, 'stairs-tuft', [380, 530, 660, 1100, 1250, 1430]),
  ...sunk(0, 'stairs-drift', [228, 548, 996]),
];

// the climb through the gates in the golden hour: off the basket onto the bare rim, a flight to a
// terrace before the open pillared gate, a second flight to a terrace that ends in a break with
// open sky under it, hops over the break on a pier and a deck hung on chains, the landing, and the
// court under the great gate (build spec 3). The rim before the first flight is laid inside the
// zone, half a screen of it, as the basket brings the heroes up into the zone's first screen
export const GATE_STAIRS = {
  label: 'Gate Stairs',
  scene: 'stairs',
  screens: 3.5,
  tiles: 'pv-stairs',
  ground: [
    [240, 0],
    [240, 8],
    [256, 8],
    [256, 16],
    [272, 16],
    [272, 24],
    [288, 24],
    [288, 32],
    [560, 32],
    [560, 40],
    [576, 40],
    [576, 48],
    [800, 48],
    [800, 16],
    [832, 16],
    [832, 0],
    [960, 0],
    [960, 48],
    [1008, 48],
    [1008, 56],
    [1024, 56],
    [1024, 64],
    [1104, 64],
    [1104, 56],
    [1120, 56],
    [1120, 48],
    [1644, 48],
  ],
  moats: [[864, 960, 'air']],
  platforms: [
    // a fallen lintel on two stumps, a piece of an upper cornice, the top of a surviving pier
    // and the raiders' plank deck hung on chains over the break
    { at: 368, width: 48, rise: 32, kind: 'tile', depth: 16 },
    { at: 640, width: 48, rise: 24, kind: 'tile', depth: 16 },
    { at: 816, width: 32, rise: 32, kind: 'tile', depth: 16 },
    { at: 880, width: 48, rise: overAir(48), kind: 'pvHangDeckStairs' },
  ],
  blocks: [
    [368, 384, 48, 32],
    [400, 416, 48, 32],
    [816, 848, 32, 16],
    [832, 848, 16, 0],
  ],
  dress: [
    ...TERRACE_BODY,
    [0, 'rim-skirt', -182],
    [232, 'rim-rock-rise', -52],
    [150, 'hawk-high', 'sky'],
    ...tufts('grass-breeze', [20, 110, 190, 300, 400, 500, 600, 700, 790, 980, 1080, 1180, 1280]),
    [110, 'cliff-rim'],
    [72, 'winch'],
    [100, 'rim-eggs'],
    [132, 'rim-frangipani-sway'],
    [216, 'lotus-post'],
    [232, 'cloth'],
    [432, 'gate-open', 'behind'],
    [612, 'lion'],
    [782, 'dead-tree'],
    [974, 'gallows'],
    [1052, 'altar'],
    [1068, 'tray'],
    [1076, 'frangipani'],
    [1142, 'naga-end-small'],
    [1232, 'gate-great', 'behind'],
    [1322, 'lion'],
  ],
  breakables: [
    [332, 'jar'],
    [392, 'jar', 'top'],
    [522, 'crate'],
    [622, 'sack'],
    [664, 'sack', 'top'],
    [992, 'crate'],
    [1152, 'crate'],
    [1292, 'jar'],
  ],
  waves: [
    { kinds: ['monk', 'sentry', 'tombguard', 'knife'], at: 400 },
    { kinds: ['roller', 'scrapper', 'sling', 'macaque'], at: 672 },
    { kinds: ['juggernaut', 'sentry', 'assassin', 'scrapper'], at: 1121 },
  ],
};

import { archOf } from '../hollow-shapes.js';
import { gridOf } from './26-phnom-banan-grid.js';
import { STAIR_DRESS, STAIR_LIGHTS } from './26-phnom-banan-stair-dress.js';
import { cover, hide } from './26-phnom-banan-tells.js';

const { at, floors, spans } = gridOf(12);

const POND = -12;

const GROUND = [
  // the bank, and the old laterite bridge over its stream
  [-16, 8],
  [-9, 16],
  [-7, 24],
  [-6, 32],
  [-1, 24],
  [0, 16],
  [1, 8],
  // the plaza at the nagas' hoods, and the first flight
  [3, 0],
  [9, 8],
  [10, 16],
  [11, 24],
  [12, 32],
  [13, 40],
  [14, 48],
  // the first landing's broken lip, the spring's hollow, and the blocks that lead out of it
  [26, 56],
  [28, -8],
  [33, 8],
  [34, 24],
  // the second landing, the ruined gallery on its plinth
  [35, 40],
  [39, 48],
  [49, 40],
  // the old drain under the broken pavilion, and the last flight
  [52, 24],
  [58, 32],
  [59, 40],
  [60, 48],
  [61, 56],
  [62, 64],
  // the raiders' landing, and the broken courses up to the bar gate
  [74, 72],
  [78, 80],
];

const vault = (from, to, rises) => archOf(at(from), at(to), rises);

const HOLLOWS = [
  // the bridge's arch
  ...vault(-7, -2, { spring: -8, crown: 16 }),
  // under the first landing: a chamber with a lamp, and an arch over the lower pond
  ...vault(15, 20, { spring: 0, crown: 24 }),
  ...vault(21, 26, { spring: 8, crown: 32 }),
  // under the second: a tall vault, open to the woods
  ...vault(40, 47, { spring: 0, crown: 32 }),
  // under the last: the mouth of the old cistern, with the woods behind it
  ...vault(64, 71, { spring: 8, crown: 40 }),
];

export const NAGA_STAIR = {
  label: 'The Naga Stair',
  scene: 'stair',
  screens: 3.5,
  tiles: 'pb-stair',
  ambience: { wind: 0.2, water: 0.15 },
  ground: floors({ from: 0, to: 1344 }, GROUND),
  flood: {
    look: 'shrine',
    eases: true,
    // the stream under the bridge stands on under every arch of the stair, down where the spring runs
    levels: [POND, POND, POND, POND],
    // the stair's last wall, before the cliff's planks
    until: 1385,
    basins: [[at(28), at(33), 0]],
  },
  hollows: HOLLOWS,
  backs: spans([
    [15, 20, 32, -56, 'st-cellar-back'],
    [52, 60, 88, 24, 'st-drain-back'],
  ]),
  platforms: [
    // the roof of the first landing's gallery
    { at: at(20), width: 80, top: 96, kind: 'pbGalleryRoof80' },
    // living roots over the torn stair
    { at: at(28), width: 128, top: 56, kind: 'stRoots128', roof: true },
    // the broken pavilion's roof stones, over the drain
    { at: at(52), width: 112, top: 88, kind: 'stPavilion112', roof: true },
  ],
  covers: [cover(at(18), 'juiceCart'), cover(at(50), 'sackSledge'), cover(at(71), 'sackSledge')],
  breakables: [
    [at(2), 'basket'],
    [at(24), 'jar'],
    [at(31), 'jar'],
    [at(43), 'crate'],
    [at(46), 'sack'],
    [at(58), 'jar', 'top'],
    [at(65), 'crate'],
  ],
  // a stone let go down the last landing, into the drain under the pavilion
  boulders: [at(57)],
  // the raiders' barricade on the old bridge, clear of every fight: whoever stands behind one stays
  fences: [at(-3)],
  waves: [
    { ...hide(['assassin', 'jackal', 'sling', 'knife'], at(18)), at: at(20) },
    { kinds: ['shield', 'bomber', 'jackal', 'juggernaut'], at: at(45) },
    { kinds: ['gongman', 'shield', 'sling', 'jackal'], at: at(68) },
  ],
  dress: STAIR_DRESS,
  lights: STAIR_LIGHTS,
};

import { CLIFF_PATH } from './26-phnom-banan-cliff-path.js';
import { SHRINE_EXIT } from './26-phnom-banan-exits.js';
import { gridOf } from './26-phnom-banan-grid.js';
import { SHRINE_DRESS, SHRINE_LIGHTS } from './26-phnom-banan-shrine-dress.js';
import { LOWER_GALLERY, PAINTED_GROUND, SHRINE_ROOF } from './26-phnom-banan-shrine-roof.js';
import { cover, hide } from './26-phnom-banan-tells.js';

const { at, floors } = gridOf(0);

const GROUND = [
  // the ledge between the two runs of planks, then the cave's mouth and the steps down out of it
  [-8, 72],
  [1, 64],
  [6, 48],
  [7, 24],
  // the low hall under the shelf, its pool between two banks
  [8, 0],
  [10, -8],
  [13, 0],
  // up onto the rimstone terraces, and down them
  [15, 32],
  [16, 64],
  [19, 48],
  [21, 32],
  [24, 16],
  [26, 0],
  // the worn dais before the drip shrine
  [38, 8],
  [49, 0],
  // the glowing pool under the rock arch
  [51, -8],
  [55, 8],
  // the squeeze, and the diggers' camp
  [56, 24],
  [60, 16],
];

// each basin brims over its rim into the next: its water stands a rim's height over its own floor
const RIM = 4;
// broad sheets over the lips, in the cave's air (phnom-banan-air-shrine-water.js)
const OWN_FALLS = { falls: false };

// a little less than its picture is long (zs-drop, 49), so its flat top is up behind the roof's rim
const DRIPSTONE = 48;

export const SHRINE_CAVE = {
  label: 'The Shrine Cave',
  scene: 'shrine',
  screens: 3,
  tiles: 'pb-shrine',
  ambience: { cave: 0.6, water: 0.3 },
  ground: floors({ from: 80, to: 1152 }, GROUND),
  gullies: CLIFF_PATH.gullies,
  fallingPlanks: CLIFF_PATH.fallingPlanks,
  flood: {
    look: 'shrine',
    glints: 'glints-pale',
    basins: [
      [at(16), at(19), 64 + RIM, OWN_FALLS],
      [at(19), at(21), 48 + RIM, OWN_FALLS],
      [at(21), at(24), 32 + RIM, OWN_FALLS],
      [at(24), at(26), 16 + RIM, OWN_FALLS],
      [at(26), at(30), RIM, OWN_FALLS],
      [at(10), at(13), -RIM],
      [at(51), at(55), -RIM / 2],
    ],
  },
  hollows: [...PAINTED_GROUND, ...LOWER_GALLERY],
  blocks: SHRINE_ROOF,
  platforms: [
    // the shelf over the low hall, the bridge over the terraces, and the arch over the pool
    { at: at(8), width: 112, top: 64, kind: 'zsShelf112', roof: true },
    { at: at(21), width: 96, top: 96, kind: 'zsBridge96', roof: true },
    { at: at(51), width: 80, top: 48, kind: 'zsArch80', roof: true },
  ],
  covers: [cover(at(5) - 10, 'crates'), cover(at(33), 'stalagmites'), cover(at(62), 'tubSledge')],
  breakables: [
    [at(2), 'jar'],
    [at(9), 'sack'],
    [at(14), 'crate'],
    [at(30) + 8, 'jar'],
    [at(58), 'sack'],
    [at(69) + 8, 'crate'],
  ],
  waves: [
    { kinds: ['hanger', 'knife', 'sling', 'hanger'], at: at(11) },
    { ...hide(['assassin', 'hanger', 'shield', 'hanger'], at(33)), at: at(30) },
    { kinds: ['juggernaut', 'hanger', 'bomber', 'jackal'], at: at(66) },
  ],
  // dripstone that comes down as he goes by under it
  fallingBlocks: [
    { at: at(27) + 12, trigger: at(26), hang: DRIPSTONE },
    { at: at(31), trigger: at(29), hang: DRIPSTONE },
  ],
  exit: SHRINE_EXIT,
  dress: SHRINE_DRESS,
  lights: SHRINE_LIGHTS,
};

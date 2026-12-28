import { archOf } from '../hollow-shapes.js';
import { GALLERY_EXIT } from './27-banteay-chhmar-exits.js';
import { GALLERY_DRESS } from './27-banteay-chhmar-gallery-dress.js';
import { gridOf } from './27-banteay-chhmar-grid.js';
import { cover, hideInDusk } from './27-banteay-chhmar-tells.js';

const { at, floors } = gridOf(0);

// the moat runs on under the plinth and shows in all its openings
const MOAT = -12;
const PLINTH = 32;
const DRAIN = 8;
const POOL = 0;
const HEAP = 80;
const WALL_TOP = 88;

const GROUND = [
  // in at the water gate
  [-9, 24],
  [-6, PLINTH],
  // the wall's drain runs out across the plinth
  [1, DRAIN],
  [4, PLINTH],
  [17, 40],
  // the fallen bay, its last roof stones out over the plinth
  [19, 48],
  [21, 64],
  [24, HEAP],
  // a nook under the bridge, and the step out of it
  [29, 16],
  [31, 48],
  // the plinth under the raiders' stage
  [32, PLINTH],
  [44, 40],
  [46, 48],
  // the sunken bay
  [47, POOL],
  [52, 16],
  [53, 24],
  // before the many-armed panel
  [55, PLINTH],
  [68, 40],
  // the fallen vault, a stair up to the wall's top
  [75, 48],
  [79, 64],
  [82, HEAP],
  [86, WALL_TOP],
];

export const CARVED_GALLERY = {
  label: 'The Carved Gallery',
  scene: 'gallery',
  screens: 4,
  tiles: 'bc-gallery',
  // the crickets begin as the light goes
  ambience: {
    water: 0.1,
    crickets: [
      [700, 0],
      [1536, 0.35],
    ],
  },
  ground: floors({ from: 16, to: 1536 }, GROUND),
  moats: [[at(84), at(86), 'air']],
  flood: {
    look: 'gallery',
    still: true,
    glints: 'glints-pale',
    levels: [MOAT, MOAT, MOAT, MOAT],
    basins: [
      [at(1), at(4), DRAIN + 4],
      [at(47), at(52), POOL + 8],
    ],
  },
  hollows: [
    ...archOf(at(-7), at(-1), { spring: 0, crown: 16 }),
    ...archOf(at(5), at(9), { spring: 0, crown: 16 }),
    ...archOf(at(10), at(17), { spring: 0, crown: 16 }),
    ...archOf(at(21), at(28), { spring: 32, crown: 56 }),
    ...archOf(at(34), at(37), { spring: 0, crown: 16 }),
    ...archOf(at(38), at(43), { spring: 0, crown: 16 }),
    ...archOf(at(58), at(61), { spring: 0, crown: 16 }),
    ...archOf(at(62), at(66), { spring: 0, crown: 16 }),
    ...archOf(at(67), at(70), { spring: 0, crown: 16 }),
    ...archOf(at(76), at(82), { spring: 16, crown: 32 }),
    ...archOf(at(88), at(95), { spring: 32, crown: 72 }),
  ],
  platforms: [
    { at: at(10), width: 112, top: 88, kind: 'bcGalleryVault112', roof: true },
    { at: at(29), width: 32, top: HEAP, kind: 'tile', roof: true },
    { at: at(32), width: 128, top: HEAP, kind: 'bcGalleryStage128', roof: true },
    { at: at(46), width: 112, top: 48, kind: 'bcFallenBeam112', roof: true },
  ],
  // their feet are over the plinth's moulding
  wallPlaces: [
    [144, 38, 'stonespear'],
    [288, 38, 'stonespear', { facing: -1 }],
    [608, 86, 'stoneshield'],
    [688, 38, 'stonespear'],
    [896, 38, 'stoneshield'],
    [1144, 38, 'stonedrum', { facing: -1 }],
  ],
  soldiersGoHome: true,
  // nobody waits behind the one in the middle
  covers: [cover(at(12), 'heap'), cover(at(40) + 8, 'sledge'), cover(at(77), 'duskCrates')],
  breakables: [
    [at(15), 'sack', 'top'],
    [at(29) + 10, 'basket'],
    // the raiders fill it at the spout
    [at(49), 'jar'],
    [at(38), 'sack', 'top'],
    [at(75) + 8, 'sack'],
  ],
  crateAt: at(45),
  waves: [
    { ...hideInDusk(['sawyer', 'knife', 'stonespear', 'stonespear'], at(12)), at: at(9) },
    { kinds: ['crater', 'sling', 'assassin', 'sawyer'], at: at(37) },
    { ...hideInDusk(['shield', 'stonedrum', 'stoneshield', 'knife'], at(77)), at: at(63) },
  ],
  exit: GALLERY_EXIT,
  dress: GALLERY_DRESS,
};

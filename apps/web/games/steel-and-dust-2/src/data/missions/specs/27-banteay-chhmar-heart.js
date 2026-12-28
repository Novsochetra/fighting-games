import { archOf } from '../hollow-shapes.js';
import { gridOf } from './27-banteay-chhmar-grid.js';
import { HEART_DRESS } from './27-banteay-chhmar-heart-dress.js';
import { cover, hideInDusk } from './27-banteay-chhmar-tells.js';

const { at, floors } = gridOf(8);

const HALL = 16;
const FIG = 64;
const SHORE = 32;
const BASIN = 8;

const GROUND = [
  // the heap's shoulder, over tumbled blocks
  [6, 56],
  [9, 64],
  [17, 72],
  // the fallen hall, and the treads out of it
  [19, HALL],
  [27, 32],
  [28, 48],
  // the great fig
  [29, FIG],
  [42, 56],
  [45, 48],
  [48, 40],
  [50, SHORE],
  // the basin the shields lie over
  [60, 40],
  [62, BASIN],
  [71, SHORE],
];

export const FALLEN_HEART = {
  label: 'The Fallen Heart',
  scene: 'heart',
  screens: 3,
  tiles: 'bc-heart',
  ambience: { water: 0.15, crickets: 1 },
  ground: floors({ from: 48, to: 1152 }, GROUND),
  flood: {
    look: 'heart',
    still: true,
    basins: [
      [at(19), at(27), HALL + 4],
      [at(62), at(71), BASIN + 8],
    ],
  },
  hollows: [
    ...archOf(at(10), at(16), { spring: 24, crown: 40, floor: 0 }),
    // the hall runs on behind the fig's roots
    ...archOf(at(31), at(39), { spring: 32, crown: 48, floor: HALL }),
  ],
  backs: [
    [at(10), at(16), 40, 0, 'bc-heart-back'],
    [at(31), at(39), 48, HALL, 'bc-heart-back'],
  ],
  platforms: [
    { at: at(10), width: 64, top: 104, kind: 'bcBlockStage64' },
    { at: at(19), width: 160, top: 72, kind: 'bcRootBridge160', roof: true },
    { at: at(36), width: 64, top: 112, kind: 'bcLogStage64' },
    { at: at(62), width: 144, top: 40, kind: 'bcShieldBridge144', roof: true },
  ],
  // each in a niche of the dress, stood up against the fig and by the basin
  wallPlaces: [
    [at(34), FIG + 8, 'stonespear'],
    [at(41) + 8, FIG + 8, 'stonedrum', { facing: -1 }],
    [at(59) + 8, SHORE + 8, 'stoneshield', { facing: -1 }],
  ],
  soldiersGoHome: true,
  // nobody waits behind the roots under the scaffold
  covers: [cover(at(16), 'roots'), cover(at(38), 'roots'), cover(at(56), 'lintel')],
  breakables: [
    [at(11), 'basket', 'top'],
    [at(22), 'jar'],
    [at(25), 'crate'],
    [at(37), 'sack', 'top'],
    [at(43), 'jar'],
    [at(52), 'crate'],
  ],
  crateAt: at(31) + 8,
  waves: [
    { ...hideInDusk(['assassin', 'sawyer', 'knife', 'crater'], at(16)), at: at(11) },
    { kinds: ['stonespear', 'crater', 'stonedrum', 'sling'], at: at(34) },
    { ...hideInDusk(['sawyer', 'stoneshield', 'assassin', 'bomber'], at(56)), at: at(54) },
  ],
  dress: HEART_DRESS,
};

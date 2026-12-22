import { colsFrom, deck, groundOf, masses, roof } from './22-sambor-prei-kuk-kit.js';
import { RAVINE_DRESS } from './22-sambor-prei-kuk-ravine-dress.js';
import { RAVINE_LIGHTS } from './22-sambor-prei-kuk-ravine-lights.js';
import { cover, hide } from './22-sambor-prei-kuk-tells.js';

const col = colsFrom(0);

const GROUND = [
  // the road in from the moat, over the fallen enclosure the great tree stands on
  [-19, 48],
  [-18, 56],
  [-17, 64],
  [-11, 56],
  [-10, 48],
  // the west rim, heaved by roots, cracked at its lip, and a ledge of it fallen half way down
  [0, 48],
  [2, 56],
  [4, 48],
  [8, 40],
  [9, 16],
  // the bed, under the west rim's overhang and on under the tower's fall
  [11, -16],
  [16, -8],
  [18, -16],
  // boulders fallen against the rock stack, the steps up onto it, and its crown
  [23, 0],
  [24, 16],
  [25, 32],
  [26, 40],
  [27, 56],
  [29, 48],
  // a boulder at its foot, so that nobody under it is without a way up
  [30, 0],
  [31, -16],
  [33, -8],
  // the cave under the east rim, and the crack in the rim the way up out of the bed
  [35, 0],
  [39, 16],
  [40, 32],
  [41, 48],
  // the wind-cut arch, its floor under the rim's last span: high enough to climb out onto the rim
  [50, 0],
  [58, 32],
  [60, 16],
  [62, 0],
  // the raiders' scaffold up onto the brick platform
  [64, 8],
  [65, 16],
  [66, 24],
  [67, 32],
  [68, 40],
  [69, 48],
  [70, 56],
  [71, 64],
];

export const THE_RAVINE = {
  label: 'The Ravine',
  scene: 'ravine',
  screens: 3,
  tiles: 'sp-ravine',
  materials: [
    [col(18), col(25), 'sp-ravine-bed'],
    [col(30), col(34), 'sp-ravine-bed'],
  ],
  ground: groundOf(col, GROUND, { end: 1152 }),
  // what the rains cut into the two rims' faces, under the road and never on it
  hollows: masses(col, [
    [-7, -6, 16, 0],
    [-6, -5, 32, 0],
    [-5, -4, 24, 0],
    [4, 5, 16, -8],
    [5, 7, 24, -8],
    [7, 8, 8, -8],
    [43, 44, 16, -8],
    [44, 46, 24, -8],
    [46, 47, 16, -8],
    // under the road out: a ledge, and the rock gone deeper beside it
    [75, 77, 48, 8],
    [77, 78, 56, -16],
    [78, 79, 48, -16],
    [79, 80, 32, -16],
  ]),
  platforms: [
    roof(col, [11, 18], 32, { depth: 8 }),
    { ...roof(col, [30, 32], 48, { depth: 8 }), bare: true },
    roof(col, [34, 39], 48, { depth: 8 }),
    // a shelf of the east rim's wall, the raiders' lookout beside it, and the arch's span
    roof(col, [40, 43], 96),
    deck(col, [44, 48], 96, { kind: 'spRaLookout64' }),
    roof(col, [50, 58], 56, { depth: 8 }),
  ],
  // the rope bridge's loose stretch
  fallingPlanks: [[col(33), 48, 32]],
  // the leaning tower on the overhang's lip, held by two raking timbers that stand in the bed, where
  // the second wave fights
  topples: [
    {
      at: col(18),
      top: 32,
      length: 128,
      look: 'tower',
      give: 36,
      deck: 'spTowerBridge',
      shores: [{ at: col(20.25) }, { at: col(22.25) }],
    },
  ],
  blocks: masses(col, [
    // the overhang, thick at its root and thin at its lip
    [11, 13, 32, 16],
    [13, 17, 32, 24],
    // the east rim's lip over its cave, thick to its last stone
    [34, 35, 48, 40],
    [35, 38, 48, 32],
    [38, 39, 48, 40],
    // the arch's span, hanging thickest at its ends
    [50, 51, 56, 32],
    [51, 57, 56, 40],
    [57, 58, 56, 32],
  ]),
  backs: masses(col, [
    [-7, -4, 32, 0],
    [4, 8, 24, -8],
    [43, 47, 24, -8],
    [75, 80, 56, -16],
    [11, 18, 32, -16, null, { ragged: 'right' }],
    [34, 39, 48, -16, null, { ragged: 'left' }],
    // the rock beside the way up out of the cave
    [39, 41, 32, 0],
    // the lookout's own wall behind the brazier
    [41, 43, 88, 48],
    // the arch's piers, behind the path through it: they step in under the span on both sides
    [50, 51, 48, -8],
    [51, 52, 48, 16],
    [52, 53, 48, 32],
    [55, 56, 48, 24],
    [56, 57, 48, 8],
    [57, 58, 48, -8],
  ]),
  covers: [cover(col(6.5), 'sorting'), cover(col(22), 'boulders'), cover(col(48.75), 'sledge')],
  dress: RAVINE_DRESS,
  lights: RAVINE_LIGHTS,
  breakables: [
    [62, 'basket'],
    [214, 'pot'],
    [590, 'sack'],
    [col(42.2), 'jar', 'top'],
    [col(62.5), 'crate'],
  ],
  waves: [
    { ...hide(['knife', 'hauler', 'grunt'], col(6.5)), at: col(3) },
    {
      ...hide(['assassin', 'bomber', 'grunt'], col(22)),
      at: col(16),
      standing: [['shorer', col(19.5), -16]],
    },
    {
      ...hide(['shield', 'knife', 'hauler'], col(48.75)),
      at: col(43),
      standing: [['sling', col(46)]],
    },
    // down the scaffold: off the near edge of the screen they stood on the rim over a hero in the arch
    { kinds: ['assassin', 'hodman', 'shield', 'knife'], at: col(54), from: 'right' },
  ],
};

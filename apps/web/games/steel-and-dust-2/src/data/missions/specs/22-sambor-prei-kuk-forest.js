import { FOREST_DRESS } from './22-sambor-prei-kuk-forest-dress.js';
import { FOREST_LIGHTS } from './22-sambor-prei-kuk-forest-lights.js';
import { colsFrom, deck, groundOf, masses, roof } from './22-sambor-prei-kuk-kit.js';
import { cover, hide } from './22-sambor-prei-kuk-tells.js';

const col = colsFrom(4);

const GROUND = [
  [0, 0],
  [4, 8],
  // the spirit house's knoll, and the dry creek's bed under the upper path
  [5, 16],
  [12, -16],
  [21, 0],
  [22, 32],
  // the gully the dead tree falls across
  [29, -16],
  [36, 0],
  [37, 16],
  [38, 32],
  // the raiders' tunnel
  [40, -16],
  [49, 0],
  [50, 16],
  [52, 8],
  // their camp, its spoil bank and the barricade on its rise, and the shore they landed on
  [53, 0],
  [61, 16],
  [66, 24],
  [69, 16],
  [70, 8],
  [71, 0],
];

// their bricks are stacked before the watch scaffold's legs, its planks 7 over them: the dove stands up there,
// its tail over their edge
function bricksUnderPlanks(at) {
  const [spot, piece, size] = cover(at, 'bricks');

  return [spot, piece, { ...size, front: true, tuft: [6, -2] }];
}

export const DRY_FOREST = {
  label: 'Dry Forest',
  scene: 'forest',
  screens: 3,
  tiles: 'sp-forest',
  ground: groundOf(col, GROUND, { end: 1152 }),
  platforms: [
    // a landing braced off the creek's bank, and the resin tappers' floor pegged round their tree
    deck(col, [9, 12], 64, { kind: 'spFoLanding48', hung: 80 }),
    roof(col, [12, 21], 64, { depth: 24 }),
    deck(col, [22.5, 26.5], 96, { kind: 'spFoPerch64' }),
    roof(col, [40, 49], 48, { depth: 24 }),
    deck(col, [41, 44], 88, { kind: 'spTrestle48' }),
    deck(col, [61, 65], 64, { kind: 'spFoScaffold64' }),
    // the raiders' lookout over the moat, bound to the last great tree
    deck(col, [67, 70], 96, { kind: 'spFoLookout48', hung: 48 }),
  ],
  // the creek's cave and the tunnel go back into the bank, and the gully has a far bank of its own
  backs: masses(col, [
    [12, 21, 56, -16],
    [29, 36, 8, -16],
    [40, 49, 40, -16],
  ]),
  // struck, the dead tree at the gully's lip comes down across it
  topples: [{ at: col(29), top: 32, length: 144, look: 'tree', deck: 'spTreeBridge' }],
  covers: [
    cover(col(14.75), 'cart', 'top'),
    cover(col(46.25), 'mound', 'top'),
    bricksUnderPlanks(col(62.5)),
  ],
  dress: FOREST_DRESS,
  lights: FOREST_LIGHTS,
  breakables: [
    // resin is tapped in this forest and stands about in its pots; the rest is the raiders'
    [col(10.75), 'jar'],
    [col(12.75), 'basket'],
    [col(23.25), 'pot', 'top'],
    [col(24.75), 'sack', 'top'],
    [col(35.375), 'jar'],
    [col(46.75), 'basket'],
    [col(51), 'crate'],
    [col(69), 'jar', 'top'],
  ],
  waves: [
    { ...hide(['knife', 'grunt', 'sling'], col(14.75)), at: col(9) },
    // one waits down in the gully, right where the dead tree comes down
    { kinds: ['knife', 'grunt'], from: 'right', at: col(25), standing: [['grunt', col(32.5)]] },
    { ...hide(['assassin', 'sling', 'knife', 'grunt'], col(46.25)), at: col(40) },
    // the first Brick Hod: nobody else throws while his bricks are learned, and he comes in late, or
    // this is the sharpest wave before the lions
    { ...hide(['knife', 'hodman', 'shield', 'grunt'], col(62.5)), at: col(55), gaps: [20, 68] },
  ],
};

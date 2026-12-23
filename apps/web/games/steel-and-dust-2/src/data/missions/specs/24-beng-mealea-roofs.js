import { ROOFS_EXIT } from './24-beng-mealea-exits.js';
import { colsFrom, deck, roof, spans } from './24-beng-mealea-grid.js';
import { ROOFS_DRESS } from './24-beng-mealea-roofs-dress.js';
import {
  CAMP,
  CREST,
  EAVE,
  RIDGE,
  ROOFS_GROUND,
  ROOFS_HOLLOWS,
  SIDE,
  UNDER_WEAK,
} from './24-beng-mealea-roofs-ground.js';
import { cover, hide } from './24-beng-mealea-tells.js';

const col = colsFrom(0);

export const GALLERY_ROOFS = {
  label: 'Gallery Roofs',
  scene: 'roofs',
  screens: 3,
  tiles: 'bm-roof',
  ambience: {
    wind: 0.32,
    // they begin as the light goes
    insects: [
      [600, 0],
      [1100, 0.14],
    ],
    calls: { creak: 24 },
    cave: [
      [180, 0],
      [220, 0.25],
      [880, 0.25],
      [920, 0],
    ],
    water: [
      [460, 0],
      [530, 0.25],
      [600, 0.25],
      [660, 0],
    ],
  },
  ground: ROOFS_GROUND,
  // the slinger on the tower stands high over the gallery's floor, but only one block and a half more than
  // that over the roof his mark is on
  throwsDown: 56,
  crateAt: col(25),
  hollows: ROOFS_HOLLOWS,
  // between the broken kerb it stands behind and the stone at the foot of the steps
  shallows: [[518, 602, { wade: 0.8, rise: -12, water: 'flood', dashed: true }]],
  platforms: [
    deck(col, [2, 5], 112, { kind: 'bmRoofWatch48', roof: true }),
    deck(col, [12, 18], RIDGE, { kind: 'bmRoofTrunk96', roof: true }),
    // the second roof, the highest walked end to end, and the stone the fig holds over it
    roof(col, [18, 28], CREST, { bare: true }),
    roof(col, [31, 32], CREST, { bare: true }),
    deck(col, [26, 29], 112, { kind: 'bmFigStone48' }),
    // the lower side roof
    roof(col, [32, 33], RIDGE, { bare: true }),
    roof(col, [33, 38], SIDE, { bare: true }),
    // the third roof, up from its broken eave to the camp, and the slinger's step on the stump of its tower
    roof(col, [42, 43], SIDE, { bare: true }),
    roof(col, [43, 45], EAVE, { bare: true }),
    roof(col, [45, 55], CAMP, { bare: true }),
    deck(col, [46, 48], 112, { kind: 'bmRoofStump32' }),
  ],
  blocks: spans(col, [
    [18, 28, CREST, SIDE],
    [31, 32, CREST, SIDE],
    [32, 33, RIDGE, 32],
    [33, 38, SIDE, 32],
    [42, 43, SIDE, 32],
    [43, 45, EAVE, 40],
    [45, 55, CAMP, 40],
  ]),
  // two cracked capping stones in the second roof: a dive, or a raider thrown down on them, and they drop
  // whoever stands there into the gallery
  slabs: [[col(29.5), CREST - UNDER_WEAK, 48]],
  slabArt: 'dress/roofs-weak',
  // far in under the roof, her light goes by
  lureBelow: [{ from: col(13), to: col(27), rise: 30 }],
  fallingPlanks: [[col(40), SIDE]],
  covers: [
    cover(col(9), 'tarp'),
    cover(col(19.5), 'stones', 'top'),
    cover(col(53.5), 'jars', 'top'),
  ],
  breakables: [
    // under the watch deck and not on it: the slinger up there wears the colour of its jars
    [col(3.5), 'basket'],
    [col(18.5), 'jar'],
    [col(27.5), 'crate', 'top'],
    [col(35), 'jar'],
    [col(39), 'crate'],
    [col(43.9), 'sack', 'top'],
    // prised open: the other crate of this zone stands in the fig, a screen back
    [col(53.5), 'crate', 0, 0, 'bmFinds'],
  ],
  fences: [col(59.4)],
  dress: ROOFS_DRESS,
  waves: [
    {
      ...hide(['knife', 'roller', 'scrapper'], col(9)),
      at: col(3),
      // one from behind would be left there by a hero who runs on
      from: 'right',
      standing: [['sling', col(3.8), 112]],
    },
    { kinds: ['macaque', 'assassin', 'macaque', 'knife'], at: col(19.5) },
    // the slinger on the tower's stump is in the picture by now
    {
      kinds: ['vaulter', 'bomber', 'vaulter'],
      at: col(35),
      standing: [['sling', col(47), 112]],
    },
    // in from the bays, as the thorns still shut the ridge ahead
    {
      ...hide(['shield', 'knife', 'assassin', 'bomber'], col(53.5)),
      at: col(47),
      from: 'left',
      standing: [['thornman', col(57.6)]],
    },
  ],
  exit: ROOFS_EXIT,
};

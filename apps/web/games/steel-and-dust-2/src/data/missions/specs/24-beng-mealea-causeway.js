import { CAUSEWAY_DRESS } from './24-beng-mealea-causeway-dress.js';
import {
  CAUSEWAY_GROUND,
  CAUSEWAY_HOLLOWS,
  EAVE_RISE,
  HANGING_SLAB,
  STAGE_END,
  TERRACE,
  onGate,
} from './24-beng-mealea-causeway-stones.js';
import { colsFrom, deck, groundOf, ledge, spans } from './24-beng-mealea-grid.js';
import { hide } from './24-beng-mealea-tells.js';

const col = colsFrom(4);

const WIDTH = 1056;
// what the raiders have moored in the first breach by the one column that still stands in it, open water on
// both its sides: from its end one jumps straight up onto the column's head
const FLOAT = { at: 346, width: 42, top: -4, kind: 'bmFloat', solid: true };
const COLUMN = { at: 388, width: 22, top: 24, kind: 'bmColumn' };
// and the one that is left of the old landing, behind the ferry's stage
const MOORING = { at: 1022, width: 26, top: 40, kind: 'bmMooring' };
// what the raiders hide behind: a carved stone they have on a sledge, half under a tarp; bamboo with a krama on
// one end of it, in the shade of the slab over the bay; and the lintel that waits for the raft
const SLEDGE = [col(17), 'moat-hide-sledge', { width: 48, height: 38 }];
const BAMBOO = [892, 'moat-hide-bamboo', { width: 40, height: 37 }];
const LINTEL = [col(68.5), 'moat-hide-lintel', { width: 50, height: 32 }];

export const NAGA_CAUSEWAY = {
  label: 'Naga Causeway',
  scene: 'causeway',
  screens: 2.75,
  tiles: 'bm-cause',
  materials: spans(col, [
    [-19, 0, 'bm-bank'],
    [60, STAGE_END, 'bm-deck'],
  ]),
  ambience: {
    water: 0.35,
    wind: 0.12,
    insects: 0.06,
    // in the wet grass of the bank, and left behind on the open water
    frogs: [
      [0, 0.16],
      [420, 0.04],
    ],
    // the raiders' bamboo and what they have moored under it
    calls: { creak: 21 },
  },
  ground: groundOf(col, CAUSEWAY_GROUND, { before: 0, end: WIDTH }),
  crateAt: col(52.4),
  moats: spans(col, [
    [21, 26, 'pool'],
    [44, 46, 'pool'],
    [47, 48, 'pool'],
  ]),
  hollows: spans(col, CAUSEWAY_HOLLOWS),
  // the sunken floor of the vaults: the moat runs a finger deep over its slabs, whose tops stand out of it
  shallows: spans(col, [[33, 37, { wade: 0.85, rise: -15, water: 'shoal' }]]),
  fallingPlanks: [[col(46), 16]],
  platforms: [
    // the raiders' bamboo lookout, over the slabs that have sunk
    deck(col, [10, 14], 56, { kind: 'bmLookout64', roof: true }),
    FLOAT,
    COLUMN,
    // the terrace, its stones in the road's own picture, and the gate house on it, run through or over:
    // its fallen stones are the step up to its eaves
    ledge(col, TERRACE, TERRACE[2], { bare: true, roof: true }),
    ...onGate(),
    // over the bay: the raiders' loading deck in the place of its crown, and the slab past it
    deck(col, [51, 55], 56, { kind: 'bmCrown64', roof: true }),
    ledge(col, HANGING_SLAB, HANGING_SLAB[2], { bare: true, roof: true }),
    MOORING,
  ],
  covers: [SLEDGE, LINTEL, BAMBOO],
  breakables: [
    [col(-11), 'jar'],
    [col(12), 'crate', 'top'],
    [366, 'jar', 'top'],
    // by the lamp in the first vault
    [col(31.7), 'jar'],
    [col(32), 'basket', 'top'],
    // and in the last one, for whoever takes the low road
    [col(38.5), 'sack'],
    [col(53.4), 'jar', 'top'],
  ],
  // on the landing's head past the bay, where its two roads are one again, with open water between it and the gong
  fences: [946],
  dress: CAUSEWAY_DRESS,
  // the slinger on the roof has the whole terrace under him
  throwsDown: 70,
  waves: [
    // along the bank, as nobody ahead gets over the first breach on his feet
    {
      ...hide(['knife', 'scrapper', 'knife'], col(17)),
      at: col(7.5),
      from: 'left',
      standing: [['sling', col(12.5), 56]],
    },
    // one over the breach behind him, which only his pole clears, and the others by the old span ahead
    {
      kinds: ['vaulter', 'shield', 'knife'],
      at: col(29),
      from: ['left', 'right', 'right'],
      standing: [['sling', col(39.4), EAVE_RISE]],
    },
    // in from the terrace, as the thorns still shut the stage
    {
      ...hide(['knife', 'vaulter', 'bomber', 'scrapper'], BAMBOO[0]),
      at: col(51.25),
      from: 'left',
      // on the floor of the bay, his hurdle across the way to the fence
      standing: [['thornman', col(56.5), -8]],
    },
  ],
};

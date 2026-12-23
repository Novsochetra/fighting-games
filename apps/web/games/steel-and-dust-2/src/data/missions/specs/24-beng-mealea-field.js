import { FIELD_DRESS } from './24-beng-mealea-field-dress.js';
import {
  FIELD_BLOCKS,
  FIELD_GROUND,
  FIELD_HOLLOWS,
  FIELD_STAGE,
  FIELD_WATER,
} from './24-beng-mealea-field-ground.js';
import { colsFrom, deck, groundOf, ledge, spans } from './24-beng-mealea-grid.js';
import { cover, hide } from './24-beng-mealea-tells.js';

const col = colsFrom(12);

const WIDTH = 1152;
const BOARDS = 48;
const LOADING = 56;
const COURT_DECK = 64;
const TERRACE = 32;
const PULLEY = col(51.625);
const CART = col(55.75);

export const RUBBLE_FIELD = {
  label: 'The Rubble Field',
  scene: 'field',
  screens: 3,
  tiles: 'bm-rubble',
  // the derrick's rope, over the noon noise of the trees
  ambience: { insects: 0.2, wind: 0.18, calls: { creak: 14 } },
  materials: spans(col, [
    [3, 9, 'bm-deck'],
    [65, 73, 'bm-deck'],
    [73, 91, 'bm-roof'],
  ]),
  ground: groundOf(col, FIELD_GROUND, { before: 0, end: WIDTH }),
  // the far end of the moat, under the landing's stage, and the sunken court
  shallows: spans(col, [[-22, -16], ...FIELD_WATER]),
  hollows: spans(col, [...FIELD_HOLLOWS, ...FIELD_STAGE]),
  blocks: spans(col, FIELD_BLOCKS),
  backs: spans(col, FIELD_HOLLOWS.slice(2)),
  // the old grey span off the boards' end, and the run of them past the library, over dry ground
  fallingPlanks: [
    [col(24), BOARDS],
    [col(59), TERRACE],
    [col(63), TERRACE],
  ],
  platforms: [
    // the raiders' road: its boards, and the high deck over the court; the gap in its boards is the
    // way down to the old floor
    deck(col, [11, 15], LOADING, { kind: 'fieldBoards64', roof: true }),
    deck(col, [15, 22], BOARDS, { kind: 'fieldBoards112', roof: true }),
    deck(col, [27, 37], COURT_DECK, { kind: 'fieldHigh160', roof: true }),
    deck(col, [39.25, 42.25], 96, { kind: 'fieldShelf48' }),
    // the brink of the terrace, with a vault's mouth under it
    ledge(col, [54, 57], TERRACE, { bare: true, roof: true }),
    // the raiders' lookout, hung out over the old spans from the first of the treads
    deck(col, [63, 66], 88, { kind: 'fieldLookout48' }),
  ],
  // the raiders' block hangs wound up over the library's front, and is let go across it as the macaques
  // come for the loot. He has to time his way past it, and it is wound up out of the way again as the
  // last wave comes in behind it, so that is his fight
  derricks: [
    {
      ...{ at: PULLEY, top: 164, length: 127, raise: 43, sway: 7 },
      ...{ reach: 36, beat: 170, wave: 2, last: 2 },
      art: 'dress/field-hung-block',
    },
  ],
  covers: [
    cover(col(13), 'planks', 'top'),
    [col(28.625), 'field-rice', { width: 44, height: 31 }],
    [col(31.5), 'field-gable', { width: 46, height: 42 }],
    [CART, 'field-cart', { width: 46, height: 40, where: 'top' }],
  ],
  breakables: [
    // in the order they take turns on the road's two sheets, the last of each kind from one of its own:
    // no two things here are alike
    [col(20.75), 'basket', 'top'],
    [col(64.25), 'basket', 'top'],
    [col(40.75), 'basket', 'top', 0, 'bmFinds'],
    [col(63), 'jar'],
    [col(35.5), 'jar', 'top'],
    [col(17.5), 'jar', 0, 0, 'bmFinds'],
    [col(23.5), 'crate'],
    [col(28.5), 'crate', 'top'],
    [col(55.25), 'crate', 0, 0, 'bmFinds'],
  ],
  dress: FIELD_DRESS,
  waves: [
    {
      ...hide(['knife', 'sawyer', 'knife'], col(13)),
      at: col(8),
      standing: [['sawyer', col(21), BOARDS]],
    },
    // in the court, and down off the deck over it
    {
      ...hide(['scrapper', 'shield', 'bomber'], col(31.5)),
      at: col(27),
      standing: [['knife', col(33), COURT_DECK]],
    },
    // while he is still in the court, or he would leave them all to the block ahead
    {
      kinds: ['macaque', 'vineman', 'macaque'],
      at: col(34),
      standing: [['sling', col(41.5), BOARDS]],
    },
    // at the brink, with the whole terrace behind him to fight on: past it the court is under water. They all
    // come over the terrace, or the fight would be drawn to the screen's far edge and off it
    {
      ...hide(['knife', 'thornman', 'bomber', 'sawyer'], CART),
      at: col(54) - 1,
      from: 'left',
    },
  ],
};

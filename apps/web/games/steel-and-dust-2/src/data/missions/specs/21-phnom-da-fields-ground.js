import { archOf } from '../hollow-shapes.js';
import { gridOf } from './21-phnom-da-grid.js';

const { at } = gridOf(4);

export const GROUND = [
  // out of the landing, over a field with young rice, up onto the first dike and its knoll
  [1, 8],
  [2, 16],
  [5, 32],
  [7, 48],
  [16, 64],
  // past the breach
  [25, 32],
  [26, 48],
  [29, 64],
  // the sluice, its channel under the road and the steps out of it to both sides
  [36, 80],
  [40, 32],
  [41, 0],
  [43, 16],
  // out by its steps onto the low bank, and up two broken treads onto the levee
  [44, 32],
  [52, 48],
  [53, 56],
  [54, 64],
  // the boats' landing under the camp, reached from the bank past the levee
  [62, 16],
  [66, 40],
  [68, 32],
];

export const HOLLOWS = [
  [at(4), at(5), 0],
  [at(5), at(6), 8],
  [at(6), at(8), 16],
  [at(8), at(9), 24],
  [at(11), at(12), 16],
  [at(12), at(13), 24],
  [at(13), at(15), 32],
  [at(15), at(16), 24],
  // the knoll stands on one narrow post, cut in under toward the breach
  [at(17), at(18), 24],
  [at(18), at(19), 32],
  [at(19), at(20), 40],
  [at(25), at(26), 16],
  [at(28), at(29), 24],
  [at(29), at(30), 32],
  // one wide low arch under the stranded boat, where the drake swims
  ...archOf(at(30), at(36), { spring: 32, crown: 40 }),
  // the low bank, washed through a hand's breadth over the water
  [at(47), at(48), 8],
  [at(48), at(52), 16],
  [at(52), at(53), 24],
  ...archOf(at(55), at(61), { spring: 32, crown: 48 }),
  [at(68), at(70), 16],
  [at(70), at(72), 8],
];

// what lies over a lower way, each as deep as it is drawn: the sluice's lintel, the levee's crest
export const BLOCKS = [
  [at(40), at(46), 80, 64],
  [at(62), at(66), 64, 48],
];

// the leaning palm is a way over the breach: level out of the knoll, then up its trunk to the crown,
// each tread as high as the trunk is drawn there (`trunk_line` in pd_zone_fields_palms.py)
const TRUNK = [
  { at: at(20), width: 48, top: 64 },
  ...[66, 68, 71, 75, 80, 86].map((top, i) => ({
    at: at(22) + i * 8,
    width: 16,
    top,
    solid: true,
    tread: true,
  })),
].map((deck) => ({ ...deck, kind: 'tile', bare: true, roof: true }));

export const DECKS = [
  { at: at(10), width: 64, top: 96, kind: 'pdFieldsWatch64' },
  // what is left of the dike under the palm's roots, a step over the sunk cart's bed
  { at: at(20), width: 16, top: 28, kind: 'tile', bare: true, tread: true },
  { at: at(21), width: 64, top: 20, kind: 'pdOxCart', solid: true },
  ...TRUNK,
  { at: at(30) + 16, width: 80, top: 98, kind: 'pdBoatTrestle' },
  // the sluice's own road, over its channel
  { at: at(40), width: 96, top: 80, kind: 'tile', bare: true, roof: true },
  { at: at(54), width: 64, top: 112, kind: 'pdFieldsStage64' },
  // the levee's crest, over the landing
  { at: at(62), width: 64, top: 64, kind: 'tile', bare: true, roof: true },
];

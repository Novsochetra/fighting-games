import { paintedHollows } from './24-beng-mealea-grid.js';

const CREST = 48;
const TERRACE = 32;
const PIT = -16;
const DROWNED = -24;

// [column, the rise from there on]
export const FIELD_GROUND = [
  // the landing's stage, and the mossy quay the outer gate stood on
  [-18, 8],
  [-17, 16],
  [-16, 24],
  [-6, 16],
  [-5, 8],
  [-4, 0],
  // a stair of fallen blocks
  [3, 8],
  [4, 16],
  [5, 24],
  [6, 32],
  [7, 40],
  [8, CREST],
  // the temple's old floor, under the raiders' boards
  [9, 16],
  [10, 0],
  [11, -8],
  [13, PIT],
  [16, -8],
  [18, PIT],
  [25, -8],
  // the paved court under the high deck
  [26, 0],
  // the great blocks the tree has its roots on, up onto the library's terrace
  [38, 16],
  [39, 32],
  [40, CREST],
  [43, 40],
  [44, TERRACE],
  // the terrace ends in the air over the old court, which sank under the run of old spans: its paving
  // breaks off into the water (FIELD_WATER), two of its stones stand out of that, and a stair goes up out
  // of it
  [54, PIT],
  [57, DROWNED],
  [58, PIT],
  [59, -8],
  [60, DROWNED],
  [62, -8],
  [64, 16],
  // the stair, up to the door in the gallery's end and down to its roof
  [65, 40],
  [66, CREST],
  [67, 56],
  [68, 64],
  [71, 56],
];

// [first column, past the last, how it is waded]: the rain that stands in the sunken court, on
// both sides of the two stones that stand out of it
export const FIELD_WATER = [
  [57, 58, { wade: 0.8, rise: -20 }],
  [60, 62, { wade: 0.8, rise: -20 }],
];

// the whole road is one painting (`field-road`), up to the roof of the gallery after the zone, and before it lies
// the quay in the crossing's own picture of the outer gate (`crossing-gate`): the kit lays none there
const PAINTED_TO = 78;
// and there begins the roofs' own, whose first wall this zone lays as well: their first two floors
const FIRST_ROOFS = [
  [78, 79, 56],
  [79, 82, 48],
];

export const FIELD_HOLLOWS = [...paintedHollows(FIELD_GROUND, PAINTED_TO), ...FIRST_ROOFS];

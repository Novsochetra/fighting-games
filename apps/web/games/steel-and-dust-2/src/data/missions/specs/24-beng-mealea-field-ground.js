const BOARDS = 48;
const TERRACE = 32;
const PIT = -16;
const DROWNED = -24;

// [column, the rise from there on]
export const FIELD_GROUND = [
  // the landing's stage, and the mossy quay the outer gate stood on
  [-16, 8],
  [-15, 16],
  [-14, 24],
  [-6, 16],
  [-5, 8],
  [-4, 0],
  // the raiders' plank ramp
  [3, 8],
  [4, 16],
  [5, 24],
  [6, 32],
  [7, 40],
  [8, BOARDS],
  // the temple's old floor under their boards: a sea of fallen blocks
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
  [40, BOARDS],
  [43, 40],
  [44, TERRACE],
  // the terrace ends in the air over the old court (FIELD_BLOCKS), which sank under the run of old spans:
  // its paving breaks off into the water (FIELD_WATER), two of its stones stand out of that, and the steps
  // go up out of it
  [54, PIT],
  [57, DROWNED],
  [58, PIT],
  [59, -8],
  [60, DROWNED],
  [62, -8],
  [64, 16],
  // the scaffold's treads, over a head of its own and down to the broken end of the gallery
  [65, 40],
  [66, BOARDS],
  [67, 56],
  [68, 64],
  [71, 56],
];

// [first column, past the last, its top, its underside]: the brink of the library's terrace
export const FIELD_BLOCKS = [[54, 57, TERRACE, 16]];

// [first column, past the last, how it is waded]: the rain that stands in the sunken court, on
// both sides of the two stones that stand out of it
export const FIELD_WATER = [
  [57, 58, { wade: 0.8, rise: -20 }],
  [60, 62, { wade: 0.8, rise: -20 }],
];

// [first column, past the last, the underside's rise, the floor's]
export const FIELD_HOLLOWS = [
  // the quay's culvert (its other mouth is in the crossing's tiles, laid to the middle of the road)
  [-9, -7, 8, -24],
  // the drain under the court, low over the screen's foot
  [29, 33, -8],
  // the two mouths of the library's undercroft, one on each side of its door, the second one under water
  [46, 49, 16, PIT],
  [50, 53, 16, -32],
  // a window of the broken gallery the scaffold reaches
  [74, 77, 24, PIT],
];

// the raiders' ramp and their stage at the road's end are pictures of their own (`field-ramp`,
// `field-trestle`): up to the walk line the ground's is taken away
export const FIELD_STAGE = [
  [3, 4, 8],
  [4, 5, 16],
  [5, 6, 24],
  [6, 7, 32],
  [7, 8, 40],
  [8, 9, BOARDS],
  [65, 66, 40],
  [66, 67, BOARDS],
  [67, 68, 56],
  [68, 71, 64],
  [71, 73, 56],
];

import { colsFrom, masses } from './22-sambor-prei-kuk-kit.js';
import { HALL_END_HOLLOWS } from './23-preah-khan-wall-end.js';

export const col = colsFrom(0);

export const GALLERY_GROUND = [
  // the jamb: a column of wall to the top of the screen
  [0, 216],
  // the heap he lands on, level under all of `arriveAt`
  [1, 64],
  // two broken courses down to the tall hall
  [7, 48],
  [8, 32],
  // a broken course of its floor: the crane stands here
  [15, 8],
  // the bay's pool, 4 px of water over his feet
  [17, -16],
  // the second heap: up onto the roof, or down under it
  [20, 8],
  [21, 40],
  // the low hall, the pool of the pedestal in its middle
  [24, -8],
  [32, -16],
  [34, -8],
  // three broken courses up to the cloister court, the first a broad one: who stands on the court's edge is
  // then a blade's length from its foot, and the raiders under him come up
  [41, 16],
  [43, 32],
  // the cloister's floor has sunk by a course round the fig door and the gable that lies there: long enough to
  // fight on, as the last wave is let loose here
  [44, 40],
  [52, 48],
  // the stair down
  [56, 32],
  [57, 16],
  [58, 8],
  [59, 0],
];

export const GALLERY_HOLLOWS = [
  ...HALL_END_HOLLOWS,
  // the cave under the landing, its arch in the dress's `landing-front`
  [col(2), col(6), 40, -40, { bare: true }],
  // the drain, which the dress's `hall-front` hides
  [col(8), col(11), 16, -40, { bare: true }],
  [col(12), col(14), 16, -40, { bare: true }],
  // the great arch under the court and a small one, the pier between them in the dress's `court-west` and `court-east`
  [col(44), col(54), 32, -40, { bare: true }],
];

const stopsHeads = { solid: true, bare: true };

// the undersides of the tall hall's vault, its corbels and the hole at 192 to 224: they stop a rising head. What is
// seen of it is one picture, `vault` in the dress; move the one and the other has to follow
export const GALLERY_VAULT = masses(col, [
  [7, 8, 216, 112, stopsHeads],
  [8, 9, 216, 96, stopsHeads],
  [9, 10, 216, 104, stopsHeads],
  [10, 12, 216, 112, stopsHeads],
  [14, 15, 216, 112, stopsHeads],
  [15, 16, 216, 104, stopsHeads],
  [16, 17, 216, 96, stopsHeads],
  [17, 18, 216, 128, stopsHeads],
]);

// none: every wall and arch behind the road is a picture of the dress's own, and the evening sky is seen past them
export const GALLERY_BACKS = [];

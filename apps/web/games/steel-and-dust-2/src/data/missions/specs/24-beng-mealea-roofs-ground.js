import { colsFrom, groundOf, spans } from './24-beng-mealea-grid.js';

const col = colsFrom(0);

const WIDTH = 1152;
export const RIDGE = 64;
export const CREST = 80;
export const SIDE = 48;
export const EAVE = 56;
export const CAMP = 72;
// the gallery's floor under the roofs that stand whole
const CELLAR = -16;
// and under the two weak stones, which are told from it
export const UNDER_WEAK = 8;

const FLOORS = [
  // the broken end of the gallery the scaffold reaches, a sag in its ridge, the first roof and the porch
  // that stands a ridge higher
  [-12, EAVE],
  [-11, SIDE],
  [-4, EAVE],
  [-3, RIDGE],
  [7, CREST],
  [11, RIDGE],
  // the gallery under the fallen bays and the second roof, walked from the heap in the first bay, over the
  // place where its floor has gone down into the crypt, through the rain water to the steps in the second
  [12, 0],
  [13, 16],
  [14, 32],
  [16, 16],
  [17, 8],
  [22, -8],
  [23, CELLAR],
  [26, -8],
  [27, 0],
  [28, UNDER_WEAK],
  [32, CELLAR],
  [38, 0],
  // a stone of the vault lies before the door of the camp's gallery, whose floor runs on under the roof
  // to where that has fallen in, and climbs out over what came down
  [40, 16],
  [41, 0],
  [42, CELLAR],
  [43, -8],
  [51, CELLAR],
  [55, 8],
  [56, SIDE - 8],
  // the ridge that sags beyond the camp, lowest where it gives way
  [57, RIDGE],
  [61, EAVE],
  [62, SIDE],
  [63, 40],
  [68, SIDE],
  [69, EAVE],
];

const HOLLOWS = [
  // a window low in the first wall
  [-9, -4, 16, CELLAR],
  // the first gallery stands open to the forest between its pillars
  [1, 7, 40, CELLAR],
  [7, 10, 48, CELLAR],
  // the drowned crypt under the gallery's floor, open on both sides of where that has fallen in: what is
  // left of the floor hangs over it, thickest where it broke
  [18, 21, 0],
  [21, 22, -8],
  [27, 28, -8],
  [28, 31, 0],
  // the last gallery, the drowned one, lies open from its pier to the zone's end: nothing holds the ridge
  // that gives way over it
  [58, 61, 40, CELLAR],
  [61, 62, 32, CELLAR],
  [62, 69, 24, CELLAR],
  [69, 72, 32, CELLAR],
];

export const ROOFS_GROUND = groundOf(col, FLOORS, { before: RIDGE, end: WIDTH });
export const ROOFS_HOLLOWS = spans(col, HOLLOWS);

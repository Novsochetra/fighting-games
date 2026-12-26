import { colsFrom, groundOf, paintedHollows, spans } from './24-beng-mealea-grid.js';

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

// the whole road is one painting (`roofs-road`), from the gallery before the zone to past its end, as far as the ride
// down shows it: the kit lays none there
const PAINTED_TO = 77;

export const ROOFS_GROUND = groundOf(col, FLOORS, { before: EAVE, end: WIDTH });
export const ROOFS_HOLLOWS = spans(col, paintedHollows(FLOORS, PAINTED_TO));

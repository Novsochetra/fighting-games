import { contour } from '../ground-shapes.js';

// the raiders' log dam across the river: two log steps up to its walkway, then its bank down to
// the road
export const LOG_DAM = contour(560, [
  [0, 8],
  [12, 8],
  [0, 16],
  [12, 16],
  [0, 24],
  [86, 24],
  [0, 10],
  [60, 10],
  [30, 0],
]);

// up beside the falls a jump at a time to the high shelf, ledges stacked over it to the spray,
// then down the far slope toward the top of the falls
export const FALLS_CLIMB = contour(60, [
  [0, 12],
  [60, 12],
  [0, 26],
  [60, 26],
  [0, 40],
  [380, 40],
  [24, 16],
  [120, 16],
  [16, 0],
]);

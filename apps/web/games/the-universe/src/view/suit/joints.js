import { add, unit } from '../sculpt/vectors.js';

export const PARTS = { body: 0, leg: 1, arm: 2, head: 3 };

export const HIP = [0.122, 0.86, 0];
export const KNEE = [0.122, 0.535, 0];
export const SHOULDER = [0.262, 1.315, 0];
export const ELBOW = [0.325, 1.095, 0];
export const NECK = [0, 1.45, 0];

export const NOZZLE = { side: 0.095, height: 1.015, depth: -0.25, long: 0.075 };

export const mirrored = ([x, y, depth], side) => [x * side, y, depth];

export const nozzleRoot = (side) => mirrored([NOZZLE.side, NOZZLE.height, NOZZLE.depth], side);

// the legs trail behind in the air, so the jets blow back and out, over them
export const nozzleAim = (side) => unit([0.25 * side, -1, -0.55]);

export const NOZZLES = [-1, 1].map((side) => ({
  at: add(nozzleRoot(side), nozzleAim(side), NOZZLE.long),
  toward: nozzleAim(side),
  wide: 0.055,
  long: 0.055,
}));

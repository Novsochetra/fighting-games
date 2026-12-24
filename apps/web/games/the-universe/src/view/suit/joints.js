export const PARTS = { body: 0, leg: 1, arm: 2, head: 3 };

export const HIP = [0.122, 0.86, 0];
export const KNEE = [0.122, 0.535, 0];
export const SHOULDER = [0.262, 1.315, 0];
export const ELBOW = [0.325, 1.095, 0];
export const NECK = [0, 1.45, 0];

export const NOZZLE = { side: 0.095, height: 0.975, depth: -0.235 };

export const mirrored = ([x, y, depth], side) => [x * side, y, depth];

// they push a little back, as the legs trail behind in the air
export const NOZZLES = [-1, 1].map((side) => ({
  at: mirrored([NOZZLE.side, NOZZLE.height, NOZZLE.depth], side),
  toward: [0, -1, -0.35],
  wide: 0.042,
  long: 0.17,
}));

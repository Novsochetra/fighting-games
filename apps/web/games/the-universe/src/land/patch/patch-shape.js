export const GRID = 32;
export const POINTS = GRID + 1;
export const SHELVES = 32;
export const SLOTS = SHELVES * SHELVES;
export const SHEET = SHELVES * POINTS;

const FACES = 8;
const LEVELS = 16;
const STEPS = 512;

// one number for one patch of one land, so that asking for it again makes no garbage
export function patchKey(stamp, [across, down, size, face]) {
  const level = Math.round(Math.log2(2 / size));
  const column = Math.round((across + 1) / size);
  const row = Math.round((down + 1) / size);

  return (((stamp * FACES + face) * LEVELS + level) * STEPS + column) * STEPS + row;
}

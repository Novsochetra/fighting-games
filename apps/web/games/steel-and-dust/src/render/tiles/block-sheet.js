// a kit's block tile (`block-<kit>.png`) is one seamless tile of its wall, laid in world space under
// every solid cell, so the courses run on unbroken across every step and block; every course and
// joint of it starts on the first row or column of a cell, so any edge the ground has falls where a
// course or a joint already starts and the tile needs no edge pieces
export const CELL = 8;
// a pixel of the tile's mortar: every course's first row is mortar end to end
export const MORTAR = [0, 0];

const wrap = (value, size) => ((value % size) + size) % size;

export function tileSource(tile, x, y) {
  return { sx: wrap(x, tile.width), sy: wrap(y, tile.height) };
}

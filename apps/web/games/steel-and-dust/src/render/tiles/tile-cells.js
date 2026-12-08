// a tile kit is one atlas of 16 x 16 cells, eight to a row, laid out alike for every kit:
// [row, first column, how many] for each piece, its variants side by side
export const TILE = 16;

const CELLS = {
  top: [0, 0, 8],
  fill: [1, 0, 8],
  // a kit whose courses differ (`fillCourses`) keeps the first course's fill apart from the second's
  fill1: [1, 0, 4],
  fill2: [1, 4, 4],
  deep: [2, 0, 8],
  capL: [3, 0, 1],
  capR: [3, 1, 1],
  faceL: [3, 2, 2],
  faceR: [3, 4, 2],
  innerL: [3, 6, 1],
  innerR: [3, 7, 1],
  under: [4, 0, 6],
  underL: [4, 6, 1],
  underR: [4, 7, 1],
  hang: [5, 0, 8],
  half: [6, 0, 4],
  ledgeL: [6, 4, 1],
  ledgeM: [6, 5, 2],
  ledgeR: [6, 7, 1],
  back: [7, 0, 8],
};

// a fixed scramble of a cell's place, so the variants fall the same way on every frame and every
// play, and neighbours seldom repeat
export function tileHash(column, row) {
  let hash = Math.imul(column ^ 0x5bd1e995, 0x27d4eb2d) ^ Math.imul(row + 0x165667b1, 0x9e3779b1);
  hash ^= hash >>> 15;

  return (Math.imul(hash, 0x85ebca6b) ^ (hash >>> 13)) >>> 0;
}

export function cellOf(piece, seed) {
  const [row, first, count] = CELLS[piece];

  return { sx: (first + (seed % count)) * TILE, sy: row * TILE };
}

export function drawCell(context, kit, { piece, seed, x, y }) {
  const { sx, sy } = cellOf(piece, seed);
  context.drawImage(kit, sx, sy, TILE, TILE, x, y, TILE, TILE);
}

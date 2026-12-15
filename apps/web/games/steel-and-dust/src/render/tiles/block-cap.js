import { CELL } from './block-sheet.js';

// a cap is one row of cells: its middle, laid in world space, then a left end, a right end and a
// lone one; an end paints its own rounded outline, and a right end is a column wider, as a right
// border lies on the first column past the wall
const MIDDLE = 32;
const ENDS = {
  left: { sx: MIDDLE, width: CELL },
  right: { sx: MIDDLE + CELL, width: CELL + 1 },
  alone: { sx: MIDDLE + CELL * 2 + 1, width: CELL + 1 },
};

export function capPiece({ x, open }) {
  if (open.left && open.right) {
    return ENDS.alone;
  }

  if (open.left || open.right) {
    return open.left ? ENDS.left : ENDS.right;
  }

  return { sx: ((x % MIDDLE) + MIDDLE) % MIDDLE, width: CELL };
}

export function drawCap(context, cap, cell) {
  const { sx, width } = capPiece(cell);

  context.drawImage(cap, sx, 0, width, CELL, cell.x, cell.y, width, CELL);
}

// a cap two cells tall carries a grass block on its second row, outlined all round, laid on every
// open side of the wall under it
export const hasGrass = (cap) => Boolean(cap) && cap.height > CELL;

export function drawGrass(context, cap, { x, y }) {
  context.drawImage(cap, 0, CELL, CELL + 1, CELL, x, y, CELL + 1, CELL);
}

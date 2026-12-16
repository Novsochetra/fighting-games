import { CELL } from './block-sheet.js';

// a cap is one row of cells: its middle, as long as the picture leaves it, laid in world space, then
// a left end, a right end and a lone one; an end paints its own rounded outline, and a right end is
// a column wider, as a right border lies on the first column past the wall
const ENDS = {
  left: { past: 0, width: CELL },
  right: { past: CELL, width: CELL + 1 },
  alone: { past: CELL * 2 + 1, width: CELL + 1 },
};
const ENDS_WIDTH = ENDS.alone.past + ENDS.alone.width;

function endOf(open) {
  if (open.left && open.right) {
    return ENDS.alone;
  }

  return open.left ? ENDS.left : ENDS.right;
}

export function capPiece(cap, { x, open }) {
  const middle = cap.width - ENDS_WIDTH;
  if (open.left || open.right) {
    const { past, width } = endOf(open);

    return { sx: middle + past, width };
  }

  return { sx: ((x % middle) + middle) % middle, width: CELL };
}

export function drawCap(context, cap, cell) {
  const { sx, width } = capPiece(cap, cell);

  context.drawImage(cap, sx, 0, width, CELL, cell.x, cell.y, width, CELL);
}

// a cap two cells tall carries a grass block on its second row, outlined all round, laid on every
// open side of the wall under it
export const hasGrass = (cap) => Boolean(cap) && cap.height > CELL;

export function drawGrass(context, cap, { x, y }) {
  context.drawImage(cap, 0, CELL, CELL + 1, CELL, x, y, CELL + 1, CELL);
}

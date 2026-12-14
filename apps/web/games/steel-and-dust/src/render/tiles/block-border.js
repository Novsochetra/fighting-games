import { CELL } from './block-sheet.js';

// wherever the wall meets open air, on every side alike, it ends in one line of its own mortar, so
// a lone block is the tile bordered all round and a long wall is bordered only on its outside; the
// tile's mortar runs on a cell's first row and column, so a bottom or a right border lies on the
// first row or column past the wall, on the same grid as the mortar inside it
function lines({ x, y, open }, corner) {
  const inset = (isRound) => (isRound ? 1 : 0);
  const topLeft = inset(corner.topLeft);
  const topRight = inset(corner.topRight);
  const bottomLeft = inset(corner.bottomLeft);

  return [
    [open.top, [x + topLeft, y, CELL - topLeft, 1]],
    [open.bottom, [x + bottomLeft, y + CELL, CELL - bottomLeft, 1]],
    [open.left, [x, y + topLeft, 1, CELL - topLeft]],
    [open.right, [x + CELL, y + topRight, 1, CELL - topRight]],
  ];
}

// the tile cuts every brick's corners back a pixel; a side of the wall that cuts a brick through
// cuts that brick's corners the same way
function cutCorners({ x, y, open }) {
  const rows = [y + 1, y + CELL - 1];

  return [
    ...rows.map((row) => [open.left, [x + 1, row, 1, 1]]),
    ...rows.map((row) => [open.right, [x + CELL - 1, row, 1, 1]]),
  ];
}

// a corner the wall turns outward round leaves out its own pixel of the border, so the line steps
// in a pixel there and the corner reads rounded; a bottom-right one is left out as it is, as the
// bottom and the right lines both end short of it
export function roundCorners(open) {
  return {
    topLeft: open.top && open.left,
    topRight: open.top && open.right,
    bottomLeft: open.bottom && open.left,
  };
}

export function borderRects(cell) {
  const drawn = [...lines(cell, roundCorners(cell.open)), ...cutCorners(cell)];

  return drawn.filter(([isOpen]) => isOpen).map(([, rect]) => rect);
}

// a capped top paints its own outline down its ends, so a ledge's underside is all it leaves
export function cappedBorderRects(cell) {
  const [, [isOpen, rect]] = lines(cell, roundCorners(cell.open));

  return isOpen ? [rect] : [];
}

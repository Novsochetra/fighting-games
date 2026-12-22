import { EDGE, edgeMask, tileAt } from '../../../../../packages/map/src/tile-grid.js';

// the map's border counts as met, as the shared grid has it: the ground runs on past the screen
export const meets = (layer, column, row, tile) => {
  const next = tileAt(layer, column, row);

  return next === null || next === tile;
};

function runTopOf(layer, column, row) {
  const tile = tileAt(layer, column, row);
  let top = row;
  while (tileAt(layer, column, top - 1) === tile) {
    top--;
  }

  return top;
}

// a grid row is half a block, as heights step by half a block; a column is laid in whole courses
// on the world's own grid of blocks (rows of the layer's `phase`), so the joints run on level
// across a stair of half steps, its top course only half a block tall where its top is off it; or,
// for a strip kit (`ownCourses`), from the column's own top
export function courseOf(layer, column, row) {
  const tile = tileAt(layer, column, row);
  const runTop = runTopOf(layer, column, row);
  const phase = layer.ownCourses ? runTop : layer.phase;
  const starts = (at) => at === runTop || (at - phase) % 2 === 0;
  const top = starts(row) ? row : row - 1;
  const rows = !starts(top + 1) && meets(layer, column, top + 1, tile) ? 2 : 1;

  return { top, rows, runTop };
}

// a course two rows tall is drawn as its piece's upper and lower halves; a course one row tall
// is a top (its upper half, the walk line in it) or, at the foot of a run, its underside
export function isLowerHalf(layer, column, row) {
  const { top, rows, runTop } = courseOf(layer, column, row);

  return row > top || (rows === 1 && top !== runTop);
}

export function halfMask(layer, column, row) {
  const tile = tileAt(layer, column, row);
  const course = courseOf(layer, column, row);
  const lower = isLowerHalf(layer, column, row);
  const sides = edgeMask(layer, column, row) & (EDGE.left | EDGE.right);
  const up = meets(layer, column, course.top - 1, tile) ? EDGE.up : 0;
  const down = meets(layer, column, course.top + course.rows, tile) ? EDGE.down : 0;

  return { lower, mask: sides | up | down, course };
}

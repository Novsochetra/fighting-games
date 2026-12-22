import { stripCellOf, wrap } from './strip-cells.js';
import { TILE } from './tile-cells.js';

// a strip kit with `tops` lays its runs from one long picture (`top-<name>.png`) by the world's own
// columns, so no stretch of road shows a cell of it twice: its lips in the first row of cells, its
// tops in the second. A taller picture goes on with a row each of undersides, whole ledges and
// treads, then eight cells of its left side and eight of its right
const RUNS = { lip: 0, t: 1, b: 2, capM: 3, halfM: 4 };
const SIDES = { l: 0, r: 8 };
const SIDE_ROW = 5;
const SIDE_CELLS = 8;

const cellIn = ({ image }, column, row) => ({ image, sx: column * TILE, sy: row * TILE });

const hasRow = (tops, row) => (row + 1) * TILE <= tops.height;

export function runCellOf({ atlas, tops }, piece, place) {
  if (tops && piece in RUNS && hasRow(tops, RUNS[piece])) {
    return cellIn(tops, wrap(place.column, tops.width / TILE), RUNS[piece]);
  }

  if (tops && piece in SIDES && hasRow(tops, SIDE_ROW)) {
    return cellIn(tops, SIDES[piece] + wrap(place.top >> 1, SIDE_CELLS), SIDE_ROW);
  }

  return { image: atlas, ...stripCellOf(piece, place) };
}

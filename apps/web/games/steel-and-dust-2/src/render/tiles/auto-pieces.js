import { EDGE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { halfMask, meets } from './auto-courses.js';

// the piece of a cell by the sides where it meets its own material (EDGE bits: up 1, right 2,
// down 4, left 8): the 3 x 3 block, the one-course ledges and the one-cell pillars
const PIECES = [
  'single',
  'colB',
  'capL',
  'bl',
  'colT',
  'colM',
  'tl',
  'l',
  'capR',
  'br',
  'capM',
  'b',
  'tr',
  'r',
  't',
  'c',
];

export const pieceOfMask = (mask) => PIECES[mask];

// a free tread or ledge half a block tall, by which of its ends are open
const TREADS = { 0: 'halfOne', [EDGE.right]: 'halfL', [EDGE.left]: 'halfR' };
const treadOf = (mask) => TREADS[mask & (EDGE.left | EDGE.right)] ?? 'halfM';

// a quarter at a course's corner whose two sides meet but whose diagonal is open is the inner
// corner there, pasted over the half's own piece
function quarterPiece(layer, { column, row, tile, mask, lower }, across) {
  const vertical = lower ? EDGE.down : EDGE.up;
  const side = across < 0 ? EDGE.left : EDGE.right;
  const diagonal = meets(layer, column + across, row + (lower ? 1 : -1), tile);
  if (mask & vertical && mask & side && !diagonal) {
    return `inner${lower ? 'B' : 'T'}${across < 0 ? 'L' : 'R'}`;
  }

  return pieceOfMask(mask);
}

const SIDES = { [-1]: 'l', 1: 'r' };

const innerOr = (quarter, piece) => (quarter.startsWith('inner') ? quarter : piece);

// each side of a column's top course by how far the ground beside it drops from its top: a block
// or more, its corner; half a block, its riser (`riserL`, `riserR`, the whole course); none, the
// plain top, unless an inner corner is cut there
function topQuarter(layer, { column, tile, course, lower }, across, quarter) {
  const open = (row) => !meets(layer, column + across, row, tile);
  if (!open(course.top)) {
    // a tread half a block tall meets the course's upper half only: under it the side is open, and
    // shown so on a grid with `openTreads`; the roads laid before that keep the plain top they had
    const bare = layer.openTreads && lower && open(course.top + 1);

    return bare ? SIDES[across] : innerOr(quarter, 't');
  }

  if (!open(course.top + 1)) {
    return across < 0 ? 'riserL' : 'riserR';
  }

  return across < 0 ? 'tl' : 'tr';
}

export function halfPieces(layer, column, row) {
  const tile = tileAt(layer, column, row);
  const { lower, mask, course } = halfMask(layer, column, row);
  if (course.rows === 1 && !(mask & (EDGE.up | EDGE.down))) {
    const tread = treadOf(mask);

    return { lower, mask, course, left: tread, right: tread };
  }

  const cell = { column, row, tile, mask, lower, course };
  const quarters = [-1, 1].map((across) => quarterPiece(layer, cell, across));
  if (course.top === course.runTop && !(mask & EDGE.up) && mask & EDGE.down) {
    const [left, right] = [-1, 1].map((across, i) => topQuarter(layer, cell, across, quarters[i]));

    return { lower, mask, course, left, right };
  }

  return { lower, mask, course, left: quarters[0], right: quarters[1] };
}

export function lipOf(mask) {
  const left = mask & EDGE.left;
  const right = mask & EDGE.right;
  if (left && right) {
    return 'lip';
  }

  if (left || right) {
    return left ? 'lipR' : 'lipL';
  }

  return 'lipOne';
}

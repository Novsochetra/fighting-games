import { EDGE } from '../../../../../packages/map/src/tile-grid.js';
import { HALF } from './auto-grid.js';
import { halfPieces } from './auto-pieces.js';
import { insetBox, layWorldTile, stripCellOf, wrap } from './strip-cells.js';
import { TILE } from './tile-cells.js';

// a pillar one block wide is its two sides, each on a course of its own, so it never repeats like
// a stack of one block
const SIDES_OF = { colM: ['l', 'r'] };

// a kit with `tops` lays its walked turf from one long picture by the world's own columns, its lip in
// the first cell and its top in the second, so no stretch of road shows a cell of it twice
const LONG_ROWS = { lip: 0, t: TILE };

function sourceOf(look, piece, { column, top }) {
  if (look.tops && piece in LONG_ROWS) {
    const { image, width } = look.tops;

    return { image, sx: wrap(column * TILE, width), sy: LONG_ROWS[piece] };
  }

  return { image: look.atlas, ...stripCellOf(piece, { column, top }) };
}

function drawRim(context, look, { cell, piece, side }) {
  if (piece === 'c') {
    return;
  }

  const { pieces, column, x, y } = cell;
  const laid = SIDES_OF[piece]?.[side] ?? piece;
  const top = pieces.course.top + (laid === 'r' ? 2 : 0);
  const { image, sx, sy } = sourceOf(look, laid, { column, top });
  const [across, down] = [side * HALF, pieces.lower ? HALF : 0];

  context.drawImage(image, sx + across, sy + down, HALF, HALF, x + across, y, HALF, HALF);
}

const isTread = ({ course, mask }) => course.rows === 1 && !(mask & (EDGE.up | EDGE.down));

// a half row's own sides: its course's top is open only in its upper half, its foot only in its
// lower one or in a tread, which is both
export function closedSides(pieces) {
  const up = pieces.lower ? EDGE.up : 0;
  const down = pieces.lower || isTread(pieces) ? 0 : EDGE.down;

  return pieces.mask | up | down;
}

export function cellAt(layer, index, row) {
  const column = layer.first + index;

  return { pieces: halfPieces(layer, index, row), column, x: column * TILE, y: row * HALF };
}

export function drawRims(context, look, cell) {
  const { left, right } = cell.pieces;
  [left, right].forEach((piece, side) => drawRim(context, look, { cell, piece, side }));
}

// where a half row's material lies, clear of the ragged edge of its open sides
export function fillBoxOf({ pieces, x, y }) {
  const { left, top, width, height } = insetBox(closedSides(pieces), HALF);

  return { x: x + left, y: y + top, width, height };
}

export function drawStripCell(context, look, cell) {
  layWorldTile(context, look.fill, fillBoxOf(cell));
  drawRims(context, look, cell);
}

export function drawLips(context, lips) {
  lips.forEach(({ cell, look, piece }) => {
    const { image, sx, sy } = sourceOf(look, piece, { column: cell.column, top: 0 });
    context.drawImage(image, sx, sy, TILE, TILE, cell.x, cell.y - TILE, TILE, TILE);
  });
}

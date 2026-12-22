import { EDGE } from '../../../../../packages/map/src/tile-grid.js';
import { AUTO_CELLS } from './auto-cells.js';
import { TILE } from './tile-cells.js';

export const wrap = (value, size) => ((value % size) + size) % size;

// the pieces that run down a side; every other runs along a top or an underside
const UPRIGHT = new Set(['l', 'r', 'riserL', 'riserR']);

// a strip kit's variants of a piece are one painted run, so a cell takes the one at its place
// along the run, never one from a scramble
export function stripCellOf(piece, { column, top }) {
  const [row, first, count] = AUTO_CELLS[piece];
  const place = UPRIGHT.has(piece) ? top >> 1 : column;

  return { sx: (first + wrap(place, count)) * TILE, sy: row * TILE };
}

// the fill stops this far inside an open side, under the rim, so a ragged edge and a rounded
// corner stay open; a top is the most even of them, as it is walked on
const INSET = 4;
const TOP_INSET = 2;

export function insetBox(mask, height = TILE) {
  const inset = (side) => (mask & side ? 0 : INSET);
  const left = inset(EDGE.left);
  const top = mask & EDGE.up ? 0 : TOP_INSET;

  return {
    left,
    top,
    width: TILE - left - inset(EDGE.right),
    height: height - top - inset(EDGE.down),
  };
}

// one tile (`picture`: an image, or the part of one from `sy` down) laid over a box in the world's
// own rows and columns, so it runs on unbroken from cell to cell and from one stretch to the next
export function layWorldTile(context, { image, sy = 0, width, height }, box) {
  for (let y = box.y; y < box.y + box.height;) {
    const fromY = wrap(y, height);
    const rows = Math.min(height - fromY, box.y + box.height - y);
    for (let x = box.x; x < box.x + box.width;) {
      const fromX = wrap(x, width);
      const columns = Math.min(width - fromX, box.x + box.width - x);
      context.drawImage(image, fromX, sy + fromY, columns, rows, x, y, columns, rows);
      x += columns;
    }

    y += rows;
  }
}

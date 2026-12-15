import { EDGE, EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { HALF } from './auto-grid.js';
import { lipOf } from './auto-pieces.js';
import { TILE } from './tile-cells.js';

// about two undersides in three carry roots, moss or a drip under them
const hangs = (seed) => seed % 3 !== 0;

// what stands on a top or hangs under an underside is kept to be drawn over every block
export function keepOver(over, cell, place) {
  const { layer, index, row, pieces } = cell;
  const open = (step) => tileAt(layer, index, row + step) === EMPTY_TILE;
  const top = !pieces.lower && !(pieces.mask & EDGE.up);
  if (top && open(-1)) {
    over.push({ ...place, piece: lipOf(pieces.mask), y: place.y - TILE });
  }

  if (pieces.lower && !(pieces.mask & EDGE.down) && open(1) && hangs(place.seed)) {
    over.push({ ...place, piece: 'hang', y: place.y + HALF });
  }
}

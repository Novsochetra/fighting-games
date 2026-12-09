import { EMPTY_TILE, tileAt } from '../../../../packages/map/src/tile-grid.js';

// the map's bottom stays open so a missed jump leaves the map, which is a death to mark
export function isSolid(tiles, column, row) {
  if (column < 0 || column >= tiles.columns) {
    return true;
  }

  const tile = tileAt(tiles, column, row);

  return tile !== null && tile !== EMPTY_TILE;
}

export function groundTop(tiles, x) {
  const column = Math.floor(x / tiles.tileSize);
  for (let row = 0; row < tiles.rows; row++) {
    if (isSolid(tiles, column, row)) {
      return row * tiles.tileSize;
    }
  }

  return null;
}

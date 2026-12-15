export const EMPTY_TILE = 0;

export const EDGE = { up: 1, right: 2, down: 4, left: 8 };

const SIDES = [
  [EDGE.up, 0, -1],
  [EDGE.right, 1, 0],
  [EDGE.down, 0, 1],
  [EDGE.left, -1, 0],
];

export function tileAt(layer, column, row) {
  const inside = column >= 0 && column < layer.columns && row >= 0 && row < layer.rows;

  return inside ? layer.data[row * layer.columns + column] : null;
}

// a tile's sides that meet the same kind of tile, so the game and the editor pick the same edge
// piece from one painted id; the map's own border counts as met, so the ground runs off the map's
// sides with no edge drawn there
export function edgeMask(layer, column, row) {
  const tile = tileAt(layer, column, row);

  return SIDES.reduce((mask, [bit, across, down]) => {
    const next = tileAt(layer, column + across, row + down);

    return next === null || next === tile ? mask | bit : mask;
  }, 0);
}

export function cellOf(layer, [x, y]) {
  const column = Math.floor(x / layer.tileSize);
  const row = Math.floor(y / layer.tileSize);

  return tileAt(layer, column, row) === null ? null : { column, row };
}

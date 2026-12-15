import { EMPTY_TILE } from '../../../../../packages/map/src/tile-grid.js';
import { GROUND_Y } from '../../config.js';
import { TILE } from './tile-cells.js';
import { surfaceOf } from './tile-ground.js';

// a grid row of an autotiled stretch is half a block: the heights step by half a block
export const HALF = TILE / 2;

// the stretch's columns, and one more on either side so its ends meet what lies past them
function emptyLayer({ fromColumn, toColumn, height }) {
  const columns = toColumn - fromColumn + 2;
  const rows = Math.ceil(height / HALF);

  return {
    tileSize: TILE,
    columns,
    rows,
    first: fromColumn - 1,
    // the rows a whole block starts on, as the road's own ground line does
    phase: (GROUND_Y / HALF) % 2,
    data: new Array(columns * rows).fill(EMPTY_TILE),
  };
}

function fillRows(layer, { index, from, to, tile }) {
  for (let row = Math.max(0, from); row < Math.min(layer.rows, to); row++) {
    layer.data[row * layer.columns + index] = tile;
  }
}

// the material a column is laid in: the zone's own kit (1) unless a stretch of it names another
// (`materials`, 2 and on)
function materialOf(materials, column) {
  const x = column * TILE + TILE / 2;
  const found = materials.findIndex(({ from, to }) => x >= from && x < to);

  return found + 2 || 1;
}

function layGround(layer, { terrain, materials }) {
  for (let index = 0; index < layer.columns; index++) {
    const column = layer.first + index;
    const surface = surfaceOf(terrain, column);
    if (Number.isFinite(surface)) {
      const tile = materialOf(materials, column);
      fillRows(layer, { index, from: Math.round(surface / HALF), to: layer.rows, tile });
    }
  }
}

// a block standing free of the ground fills the columns it covers, as the older kits lay it
function layMass(layer, { mass, materials }) {
  const first = Math.floor(mass.from / TILE);
  const last = Math.ceil(mass.to / TILE) - 1;
  for (let column = Math.max(first, layer.first); column <= last; column++) {
    const index = column - layer.first;
    if (index < layer.columns) {
      const [from, to] = [Math.round(mass.top / HALF), Math.round(mass.bottom / HALF)];
      fillRows(layer, { index, from, to, tile: materialOf(materials, column) });
    }
  }
}

export function autoLayer(terrain, { fromColumn, toColumn, height, masses = [], materials = [] }) {
  const layer = emptyLayer({ fromColumn, toColumn, height });

  layGround(layer, { terrain, materials });
  masses.forEach((mass) => layMass(layer, { mass, materials }));

  return layer;
}

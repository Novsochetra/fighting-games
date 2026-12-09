import { tileAt } from '../../../map/src/tile-grid.js';
import { withLayer } from './map-edits.js';

const NEIGHBOURS = [
  [1, 0],
  [-1, 0],
  [0, 1],
  [0, -1],
];

export function paintCells(map, layerId, { cells, tile }) {
  const layer = map.layers.find((found) => found.id === layerId);
  const changed = cells.filter(({ column, row }) => tileAt(layer, column, row) !== tile);
  if (changed.length === 0) {
    return map;
  }

  return withLayer(map, layerId, (found) => {
    const data = [...found.data];
    for (const { column, row } of changed) {
      data[row * found.columns + column] = tile;
    }

    return { ...found, data };
  });
}

export function cellsBetween(from, to) {
  const cells = [];
  for (let row = Math.min(from.row, to.row); row <= Math.max(from.row, to.row); row++) {
    for (
      let column = Math.min(from.column, to.column);
      column <= Math.max(from.column, to.column);
      column++
    ) {
      cells.push({ column, row });
    }
  }

  return cells;
}

export function floodCells(layer, start) {
  const tile = tileAt(layer, start.column, start.row);
  const seen = new Set([start.row * layer.columns + start.column]);
  const cells = [start];
  for (let i = 0; i < cells.length; i++) {
    for (const [across, down] of NEIGHBOURS) {
      const column = cells[i].column + across;
      const row = cells[i].row + down;
      const index = row * layer.columns + column;
      if (!seen.has(index) && tileAt(layer, column, row) === tile) {
        seen.add(index);
        cells.push({ column, row });
      }
    }
  }

  return cells;
}

// a quick stroke skips cells between two pointer moves; this fills them in
export function cellsAlong(from, to) {
  const steps = Math.max(Math.abs(to.column - from.column), Math.abs(to.row - from.row), 1);
  const cells = [];
  for (let i = 0; i <= steps; i++) {
    const column = Math.round(from.column + ((to.column - from.column) * i) / steps);
    const row = Math.round(from.row + ((to.row - from.row) * i) / steps);
    cells.push({ column, row });
  }

  return cells;
}

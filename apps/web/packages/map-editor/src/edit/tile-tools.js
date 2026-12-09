import { layerOf } from '../../../map/src/map-layers.js';
import { cellOf } from '../../../map/src/tile-grid.js';
import { commit, mapOf, preview } from './editor-state.js';
import { cellsAlong, cellsBetween, floodCells, paintCells } from './tile-edits.js';

export const tilesLayerId = (kit) =>
  Object.keys(kit.layers).find((id) => kit.layers[id].type === 'tiles') ?? null;

function cellUnder(map, kit, spot) {
  const layer = layerOf(map, tilesLayerId(kit));

  return layer ? { layer, cell: cellOf(layer, spot) } : { layer, cell: null };
}

export function pressTiles(state, { spot, kit }) {
  const map = mapOf(state);
  const { layer, cell } = cellUnder(map, kit, spot);
  if (!cell) {
    return { state };
  }

  const { paint, tile } = state.tool;
  if (paint === 'fill') {
    return {
      state: commit(state, paintCells(map, layer.id, { cells: floodCells(layer, cell), tile })),
    };
  }

  const drag = { type: 'tiles', layerId: layer.id, start: cell, last: cell, from: map };

  return { state: preview(state, paintCells(map, layer.id, { cells: [cell], tile })), drag };
}

export function dragTiles(state, { drag, spot, kit }) {
  const { cell } = cellUnder(mapOf(state), kit, spot);
  if (!cell) {
    return state;
  }

  const { paint, tile } = state.tool;
  const painted =
    paint === 'box'
      ? paintCells(drag.from, drag.layerId, { cells: cellsBetween(drag.start, cell), tile })
      : paintCells(mapOf(state), drag.layerId, { cells: cellsAlong(drag.last, cell), tile });
  drag.last = cell;

  return preview(state, painted);
}

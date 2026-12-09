import { EDGE, EMPTY_TILE, edgeMask, tileAt } from '../../../map/src/tile-grid.js';

const EDGE_PX = 2;

function drawEdges(context, { layer, column, row, unit }) {
  const size = layer.tileSize;
  const width = EDGE_PX * unit;
  const [x, y] = [column * size, row * size];
  const mask = edgeMask(layer, column, row);
  const sides = [
    [EDGE.up, x, y, size, width],
    [EDGE.down, x, y + size - width, size, width],
    [EDGE.left, x, y, width, size],
    [EDGE.right, x + size - width, y, width, size],
  ];
  for (const [, ...box] of sides.filter(([bit]) => !(mask & bit))) {
    context.fillRect(...box);
  }
}

function visibleColumns(layer, span) {
  const first = Math.max(0, Math.floor(span.left / layer.tileSize));
  const last = Math.min(layer.columns - 1, Math.floor(span.right / layer.tileSize));

  return { first, last };
}

function drawLayer(context, { layer, kit, palette, unit, span }) {
  const { first, last } = visibleColumns(layer, span);
  for (let row = 0; row < layer.rows; row++) {
    for (let column = first; column <= last; column++) {
      const tile = tileAt(layer, column, row);
      if (tile !== EMPTY_TILE) {
        const size = layer.tileSize;
        context.fillStyle = palette.tiles[kit.tiles?.[tile]?.color] ?? palette.object;
        context.fillRect(column * size, row * size, size, size);
        context.fillStyle = palette.edge;
        drawEdges(context, { layer, column, row, unit });
      }
    }
  }
}

export function drawTiles(context, { map, kit, palette, unit, span }) {
  for (const layer of map.layers.filter((found) => found.type === 'tiles')) {
    drawLayer(context, { layer, kit, palette, unit, span });
  }
}

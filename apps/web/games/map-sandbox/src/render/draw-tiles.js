import { EDGE, EMPTY_TILE, edgeMask, tileAt } from '../../../../packages/map/src/tile-grid.js';
import { TILE_COLORS } from '../art/palette.js';
import { VIEW_WIDTH } from '../config.js';

const TOP_EDGE = 3;
const SIDE_EDGE = 1;

function drawEdges(context, { tiles, column, row, color }) {
  const size = tiles.tileSize;
  const [x, y] = [column * size, row * size];
  const mask = edgeMask(tiles, column, row);
  context.fillStyle = color;
  if (!(mask & EDGE.up)) {
    context.fillRect(x, y, size, TOP_EDGE);
  }

  if (!(mask & EDGE.left)) {
    context.fillRect(x, y, SIDE_EDGE, size);
  }

  if (!(mask & EDGE.right)) {
    context.fillRect(x + size - SIDE_EDGE, y, SIDE_EDGE, size);
  }
}

function drawTile(context, { tiles, column, row }) {
  const colors = TILE_COLORS[tileAt(tiles, column, row)];
  const size = tiles.tileSize;
  context.fillStyle = colors.fill;
  context.fillRect(column * size, row * size, size, size);
  drawEdges(context, { tiles, column, row, color: colors.edge });
}

export function drawTiles(context, { tiles, camera }) {
  const first = Math.max(0, Math.floor(camera / tiles.tileSize));
  const last = Math.min(tiles.columns - 1, Math.floor((camera + VIEW_WIDTH) / tiles.tileSize));
  for (let row = 0; row < tiles.rows; row++) {
    for (let column = first; column <= last; column++) {
      if (tileAt(tiles, column, row) !== EMPTY_TILE) {
        drawTile(context, { tiles, column, row });
      }
    }
  }
}

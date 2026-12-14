import { VIEW_HEIGHT } from '../../config.js';
import { borderRects, roundCorners } from './block-border.js';
import { CELL, MORTAR, tileSource } from './block-sheet.js';
import { depthsDown, openSides, solidGrid } from './solid-grid.js';

// the wall darkens by the kit's old 16 px blocks, as the cells it replaces did: lit for two
// under a top, then a step darker each block
const LIT_BLOCKS = 2;
const BLOCK_CELLS = 2;
const ROWS = Math.ceil(VIEW_HEIGHT / CELL);

function shadeDepth(context, { x, y, depth }, shading) {
  const steps = Math.floor(depth / BLOCK_CELLS) - LIT_BLOCKS;
  if (!shading?.depthShade || !shading.color || steps <= 0) {
    return;
  }

  context.globalAlpha = Math.min(shading.depthMax ?? 1, steps * shading.depthShade);
  context.fillStyle = shading.color;
  context.fillRect(x, y, CELL, CELL);
  context.globalAlpha = 1;
}

function drawTilePart(context, tile, { x, y, open }) {
  const { sx, sy } = tileSource(tile, x, y);
  if (!roundCorners(open).topLeft) {
    context.drawImage(tile, sx, sy, CELL, CELL, x, y, CELL, CELL);
    return;
  }

  context.drawImage(tile, sx + 1, sy, CELL - 1, 1, x + 1, y, CELL - 1, 1);
  context.drawImage(tile, sx, sy + 1, CELL, CELL - 1, x, y + 1, CELL, CELL - 1);
}

function drawCell(context, tile, { solid, cell, depth, shading }) {
  const x = cell.column * CELL;
  const y = cell.row * CELL;
  const open = openSides(solid, cell);

  drawTilePart(context, tile, { x, y, open });
  shadeDepth(context, { x, y, depth }, shading);

  const [mortarX, mortarY] = MORTAR;
  borderRects({ x, y, open }).forEach((rect) => {
    context.drawImage(tile, mortarX, mortarY, 1, 1, ...rect);
  });
}

// the ground of a stretch and the blocks over it, laid from one tile cell by cell: what is drawn is
// what the fighters stand on, the same wall under every step, ledge and block
export function drawBlockGround(context, tile, { terrain, masses, from, to, shading }) {
  const solid = solidGrid(terrain, masses);

  for (let column = Math.floor(from / CELL); column < Math.ceil(to / CELL); column++) {
    const depths = depthsDown(solid, { column, rows: ROWS });
    depths.forEach((depth, row) => {
      if (depth >= 0) {
        drawCell(context, tile, { solid, cell: { column, row }, depth, shading });
      }
    });
  }
}

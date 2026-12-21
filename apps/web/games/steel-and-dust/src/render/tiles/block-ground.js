import { VIEW_HEIGHT } from '../../config.js';
import { borderRects, cappedBorderRects, roundCorners } from './block-border.js';
import { drawCap, drawGrass, hasGrass } from './block-cap.js';
import { CELL, MORTAR, tileSource } from './block-sheet.js';
import { endStoneX, endsNear } from './end-stones.js';
import { depthsDown, openSides, solidGrid } from './solid-grid.js';

// the wall darkens by the kit's old 16 px blocks, as the cells it replaces did: lit for two
// under a top, then a step darker each block
const LIT_BLOCKS = 2;
const BLOCK_CELLS = 2;
const ROWS = Math.ceil(VIEW_HEIGHT / CELL);

export function depthShadeAt(depth, shading) {
  const steps = Math.floor(depth / BLOCK_CELLS) - LIT_BLOCKS;
  if (!shading?.depthShade || !shading.color || steps <= 0) {
    return 0;
  }

  return Math.min(shading.depthMax ?? 1, steps * shading.depthShade);
}

function shadeDepth(context, { x, y, depth }, shading) {
  const alpha = depthShadeAt(depth, shading);
  if (alpha <= 0) {
    return;
  }

  context.globalAlpha = alpha;
  context.fillStyle = shading.color;
  context.fillRect(x, y, CELL, CELL);
  context.globalAlpha = 1;
}

function drawTilePart(context, tile, { x, y, open, from = x }) {
  const { sx, sy } = tileSource(tile, from, y);
  if (!roundCorners(open).topLeft) {
    context.drawImage(tile, sx, sy, CELL, CELL, x, y, CELL, CELL);
    return;
  }

  context.drawImage(tile, sx + 1, sy, CELL - 1, 1, x + 1, y, CELL - 1, 1);
  context.drawImage(tile, sx, sy + 1, CELL, CELL - 1, x, y + 1, CELL, CELL - 1);
}

const isCapped = (solid, column, row) => solid(column, row) && !solid(column, row - 1);

function isGrassy(solid, { column, row }, grass) {
  const sideOpen = !solid(column - 1, row) || !solid(column + 1, row);

  return grass && solid(column, row) && solid(column, row - 1) && sideOpen;
}

// a wall beside a capped top or a grass block closes that joint as it would an open side, so the cap
// or the block meets a brick end, never half a brick
function wallSides(solid, { column, row }, { open, grass }) {
  const joins = (beside) =>
    isCapped(solid, beside, row) || isGrassy(solid, { column: beside, row }, grass);

  return { ...open, left: open.left || joins(column - 1), right: open.right || joins(column + 1) };
}

const sidesAt = (solid, cell, cap) =>
  wallSides(solid, cell, { open: openSides(solid, cell), grass: hasGrass(cap) });

// where along the tile a cell of the wall is read from, so its courses end in whole stones
function stoneFrom(solid, { cell, x, y, stones, cap }) {
  if (!stones) {
    return x;
  }

  return endStoneX(stones, {
    x,
    y,
    ...endsNear((near) => sidesAt(solid, near, cap), cell, stones),
  });
}

// a cap is drawn after the wall left of it, so it lays that joint's line itself
function capRects(solid, { column, row }, { x, y, open }) {
  const rects = cappedBorderRects({ x, y, open });
  const joined = solid(column - 1, row) && !isCapped(solid, column - 1, row);

  return joined ? [...rects, [x, y, 1, CELL]] : rects;
}

function drawWall(context, tile, { x, y, open, depth, shading, from }) {
  drawTilePart(context, tile, { x, y, open, from });
  shadeDepth(context, { x, y, depth }, shading);

  return borderRects({ x, y, open });
}

function drawCellOfCappedKit(context, tile, { solid, cell, x, y, open, depth, shading, cap }) {
  if (open.top) {
    drawCap(context, cap, { x, y, open });
    return capRects(solid, cell, { x, y, open });
  }

  const sides = sidesAt(solid, cell, cap);
  const from = stoneFrom(solid, { cell, x, y, stones: shading?.wholeEnds, cap });

  return drawWall(context, tile, { x, y, open: sides, depth, shading, from });
}

// a grass block is drawn last, so it covers the wall's border round its cell
function drawCell(context, tile, { solid, cell, depth, shading, cap }) {
  const x = cell.column * CELL;
  const y = cell.row * CELL;
  const open = openSides(solid, cell);

  const rects = cap
    ? drawCellOfCappedKit(context, tile, { solid, cell, x, y, open, depth, shading, cap })
    : drawWall(context, tile, { x, y, open, depth, shading });

  const [mortarX, mortarY] = MORTAR;
  rects.forEach((rect) => {
    context.drawImage(tile, mortarX, mortarY, 1, 1, ...rect);
  });

  if (isGrassy(solid, cell, hasGrass(cap))) {
    drawGrass(context, cap, { x, y });
  }
}

// the ground of a stretch and the blocks over it, laid from one tile cell by cell: what is drawn is
// what the fighters stand on, the same wall under every step, ledge and block
export function drawBlockGround(context, tile, { terrain, masses, from, to, shading, cap }) {
  const solid = solidGrid(terrain, masses);

  for (let column = Math.floor(from / CELL); column < Math.ceil(to / CELL); column++) {
    const depths = depthsDown(solid, { column, rows: ROWS });
    depths.forEach((depth, row) => {
      if (depth >= 0) {
        drawCell(context, tile, { solid, cell: { column, row }, depth, shading, cap });
      }
    });
  }
}

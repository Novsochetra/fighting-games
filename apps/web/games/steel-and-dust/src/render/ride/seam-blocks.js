import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { groundAt } from '../../sim/stage/terrain.js';
import { drawCap } from '../tiles/block-cap.js';
import { depthShadeAt } from '../tiles/block-ground.js';
import { CELL, MORTAR, tileSource } from '../tiles/block-sheet.js';

// a kit laid from one block tile carries that same wall on past the cut, course for course on the
// world's own rows, so nothing tells where the zone's picture ends: under a zone down to a course's
// end and a row of its slabs, over a zone one course and the slabs that top it
const COURSE = CELL * 2;
const UNDER_END = Math.ceil(VIEW_HEIGHT / COURSE) * COURSE + COURSE * 2;
const OVER_START = -COURSE;
const SHADOW = [0.5, 0.36, 0.22, 0.1];
const NO_ENDS = { left: false, right: false };

function columnsOf(cameraX) {
  const first = Math.floor(cameraX / CELL);

  return Array.from({ length: VIEW_WIDTH / CELL + 2 }, (_, i) => (first + i) * CELL);
}

const inGap = (gap, x) => Boolean(gap) && x + CELL > gap.from && x < gap.to;

function drawWallCell(context, tile, { x, y }) {
  const { sx, sy } = tileSource(tile, x, y);
  context.drawImage(tile, sx, sy, CELL, CELL, x, y, CELL, CELL);
}

function drawMortar(context, tile, [x, y, width, height]) {
  const [mortarX, mortarY] = MORTAR;
  context.drawImage(tile, mortarX, mortarY, 1, 1, x, y, width, height);
}

function shade(context, { x, y, alpha, color, height = CELL }) {
  if (alpha <= 0) {
    return;
  }

  context.globalAlpha = alpha;
  context.fillStyle = color;
  context.fillRect(x, y, CELL, height);
  context.globalAlpha = 1;
}

function drawSlabs(context, { block, cap }, { x, y }) {
  if (cap) {
    drawCap(context, cap, { x, y, open: NO_ENDS });
  } else {
    drawWallCell(context, block, { x, y });
  }

  drawMortar(context, block, [x, y, CELL, 1]);
  drawMortar(context, block, [x, y + CELL, CELL, 1]);
}

function drawUnderColumn(context, wall, { x, top }) {
  const { shading } = wall;
  const alphaAt = (y) => depthShadeAt((y - top) / CELL, shading);

  for (let y = VIEW_HEIGHT; y < UNDER_END; y += CELL) {
    drawWallCell(context, wall.block, { x, y });
    shade(context, { x, y, alpha: alphaAt(y), color: shading.color });
  }

  drawSlabs(context, wall, { x, y: UNDER_END });
  shade(context, { x, y: UNDER_END, alpha: alphaAt(VIEW_HEIGHT), color: shading.color });
  SHADOW.forEach((alpha, row) => {
    const y = UNDER_END + CELL + 1 + row * 2;
    shade(context, { x, y, alpha, color: shading.color, height: 2 });
  });
}

function drawOverColumn(context, wall, { x }) {
  for (let y = OVER_START; y < 0; y += CELL) {
    drawWallCell(context, wall.block, { x, y });
  }

  drawSlabs(context, wall, { x, y: OVER_START - CELL });
}

// `offsetY` is the row of the screen the zone's own top is on; `gap`, on the screen, a hole the
// heroes fell through
export function drawBlockSeam(painter, wall, { cameraX, offsetY, below, gap, terrain }) {
  const { context } = painter;
  const left = Math.round(cameraX);

  context.save();
  context.translate(-left, offsetY);
  for (const x of columnsOf(left)) {
    if (!below) {
      drawOverColumn(context, wall, { x });
    } else if (!inGap(gap, x - left)) {
      drawUnderColumn(context, wall, { x, top: groundAt(terrain, x + CELL / 2) });
    }
  }

  context.restore();
}

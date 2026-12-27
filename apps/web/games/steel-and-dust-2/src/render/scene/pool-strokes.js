import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { hashInt } from '../../lib/math.js';

// still water under a wide sky: short level strokes, each row on a slow way of its own, longer and darker
// toward the viewer; and an edge that laps against the stone instead of a ruled line
const CELL = 46;
const FIRST_ROW = 3;
const LAP_CELL = 15;
const LAP_TICKS = 34;
const WET = { cell: 7, alpha: 0.5, rows: 2 };

const shareOf = (seed) => (hashInt(seed) % 1000) / 1000;

function cellsIn({ from, to }, { cell, shift, cameraX }) {
  const left = Math.max(from, cameraX) - shift;
  const right = Math.min(to, cameraX + VIEW_WIDTH) - shift;
  const first = Math.floor(left / cell);

  return Array.from({ length: Math.max(0, Math.ceil(right / cell) - first) }, (_, i) => first + i);
}

function dash(painter, span, { x, row, length, high = 1 }) {
  const from = Math.max(span.from, x);
  const to = Math.min(span.to, x + length);
  if (to > from) {
    painter.rect(from, row, to - from, high);
  }
}

function strokeRow(painter, span, { below, strokes, tick, cameraX }) {
  const shift = Math.round(tick * (below % 2 ? 0.05 : -0.04) * (1 + below / 12));

  for (const cell of cellsIn(span, { cell: CELL, shift, cameraX })) {
    const seed = cell * 131 + below * 17;
    const length = 3 + Math.floor(shareOf(seed) * (6 + below));
    const x = cell * CELL + shift + Math.floor(shareOf(seed + 1) * (CELL - length));
    // the lightest strokes, the sky's, lie far off under the bank; the darkest by the viewer
    const depth = below / (VIEW_HEIGHT - span.level);
    const pick = Math.floor((depth * 0.7 + shareOf(seed + 2) * 0.5) * strokes.length);
    painter.use(strokes[Math.min(strokes.length - 1, pick)]);
    dash(painter, span, { x, row: span.level + below, length });
  }
}

function wetBand(painter, span, { colors, cameraX }) {
  const { wet = WET.rows, strokes } = colors;
  painter.alpha(WET.alpha).use(strokes[strokes.length - 1]);
  for (const cell of cellsIn(span, { cell: WET.cell, shift: 0, cameraX })) {
    const high = wet + (hashInt(cell * 73) % 3);
    dash(painter, span, { x: cell * WET.cell, row: span.level - high, length: WET.cell, high });
  }
}

function lappingEdge(painter, span, { colors, tick, cameraX }) {
  const { fade: [water] = [colors.body], lap = [colors.line, colors.strokes[0]] } = colors;

  for (const cell of cellsIn(span, { cell: LAP_CELL, shift: 0, cameraX })) {
    const seed = cell * 57 + Math.floor(tick / LAP_TICKS + shareOf(cell) * 4);
    const high = [0, 1, 1, 2][hashInt(cell * 29) % 4];
    const length = 6 + Math.floor(shareOf(seed) * 9);
    const x = cell * LAP_CELL + (hashInt(seed) % 4);

    painter.alpha(1).use(water);
    dash(painter, span, { x, row: span.level - high, length, high });
    painter.use(shareOf(seed + 3) < 0.3 ? lap[0] : lap[1]);
    dash(painter, span, { x: x + 1, row: span.level - high, length: Math.ceil(length * 0.7) });
  }
}

export function drawWaterEdge(painter, span, { colors, tick, cameraX }) {
  wetBand(painter, span, { colors, cameraX });
  lappingEdge(painter, span, { colors, tick, cameraX });
}

export function drawPoolStrokes(painter, span, { colors, tick, cameraX }) {
  drawWaterEdge(painter, span, { colors, tick, cameraX });

  for (let below = FIRST_ROW; span.level + below < VIEW_HEIGHT; below += 2) {
    strokeRow(painter, span, { below, strokes: colors.strokes, tick, cameraX });
  }
}

import { FX_COLORS } from '../../art/fx-colors.js';
import { WORLD_SIZE } from '../../data/fx-sprites.js';
import { STONE_LASTS } from '../../sim/bosses/krut/calm-frames.js';
import { drawFxFrame } from '../fx/fx-sheets.js';

const TALL = 92;
const HALF = 60;

// the line the stone has climbed to, from his soles up, ragged so it never cuts him straight
const brokenLine = (column) =>
  Math.round(
    Math.sin(column * 0.31) * 3 + Math.sin(column * 0.83) * 2 + Math.sin(column * 2.1) * 1.4,
  );

function stepsOf({ x, y }, climbed) {
  return Array.from({ length: HALF * 2 }, (_, column) => ({
    left: Math.round(x) - HALF + column,
    edge: Math.round(y) - Math.round(climbed) + brokenLine(column),
  }));
}

function clipped(context, boxes, draw) {
  context.save();
  context.beginPath();
  boxes.forEach((box) => context.rect(...box));
  context.clip();
  draw();
  context.restore();
}

const boxesOf = (steps, above, height) =>
  steps.map(({ left, edge }) => [left, edge - above, 1, height]);

const isStoneKrut = ({ yielding }) =>
  yielding?.ends === 'krut' && (yielding.phase === 'stone' || yielding.phase === 'rest');

// Krut's end: from his feet up he turns into the guardian the wall is missing, a picture on the wall's
// own grid and in its light, whichever way he came to it; `draw` paints him as he lived
export function drawKrutTurning(painter, { fighter, fxSheets }, draw) {
  if (!isStoneKrut(fighter) || !fxSheets?.ready.krutStonePainted) {
    draw();
    return;
  }

  const { x, y, yielding } = fighter;
  const at = { name: 'krutStonePainted', frame: 0, x: Math.round(x), y, scale: WORLD_SIZE };
  if (yielding.phase === 'rest') {
    drawFxFrame(painter, fxSheets, at);
    return;
  }

  const { context } = painter;
  const steps = stepsOf(fighter, (yielding.time / STONE_LASTS) * TALL);
  clipped(context, boxesOf(steps, 0, TALL * 2), () => drawFxFrame(painter, fxSheets, at));
  clipped(context, boxesOf(steps, TALL * 2, TALL * 2), draw);

  const lit = steps.filter((_, column) => (column + (yielding.time >> 1)) % 11 < 7);
  clipped(context, boxesOf(lit, 0, 1), () =>
    drawFxFrame(painter, fxSheets, { ...at, tint: FX_COLORS.sunWhite }),
  );
}

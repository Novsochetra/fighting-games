import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { DRIFT_RISE, sunkShare } from '../../sim/hazards/flood-drift.js';
import { STEP_BLOCK, isCracking } from '../../sim/hazards/step-blocks.js';
import { drawFxFrame, fxFrameAt } from './fx-sheets.js';
import { drawSpill } from './spout-spill.js';

const SCALE = 2;
const MARK_HALF = 10;
const TURNS = 6;
const WHOLE = 6;
const CRACKED = 7;
const DRIFT_TALL = 34;
const BOB = 0.09;
// a spout's foot stands this far before the row of the water at the road's back
const NEARER = 7;

// where it bursts: out of the flood over the paving, or out of the water just past its back edge
function footOf({ y, under, behind = null }) {
  if (under > 0 || behind === null) {
    return y;
  }

  return Math.min(y, behind + NEARER);
}

function drawBoil(painter, spout, sheets) {
  const { x } = spout;
  const y = spout.y - (spout.under > 0 ? spout.under + 2 : 0);
  const quick = spout.time > -14 ? 1 : 2;
  painter.alpha((spout.time >> quick) & 1 ? 0.65 : 0.35).use(COLORS.red);
  painter.rect(x - MARK_HALF, y - 1, MARK_HALF * 2, 4);
  painter.use(FX_COLORS.dangerLight).rect(x - MARK_HALF, y - 1, MARK_HALF * 2, 1);
  painter.alpha(1);

  const water = spout.under > 0 ? y : footOf(spout);
  const { frames, ticks } = FX_SPRITES.floodBoil;
  const frame = Math.floor((spout.time + 600) / (quick === 1 ? ticks - 2 : ticks)) % frames;
  drawFxFrame(painter, sheets, {
    name: 'floodBoil',
    frame,
    x,
    y: water + 2,
    scale: SCALE,
  });
}

// it lies on the paving under everyone's feet, or, where the flood covers that, on the water
export function drawSpoutMark(painter, spout, sheets) {
  if (spout.time < 0 && !spout.under) {
    drawBoil(painter, spout, sheets);
  }
}

export function drawSpout(painter, spout, sheets) {
  if (spout.time < 0) {
    if (spout.under > 0) {
      drawBoil(painter, spout, sheets);
    }

    return;
  }

  const frame = fxFrameAt('floodSpout', spout.time);
  const y = footOf(spout);
  drawFxFrame(painter, sheets, { name: 'floodSpout', frame, x: spout.x, y, scale: SCALE });
  if (y < spout.y) {
    drawSpill(painter, spout);
  }
}

function drawLandingSpot(painter, { to, time }) {
  const share = time / STEP_BLOCK.flight;
  const half = Math.round(8 + share * (STEP_BLOCK.size / 2 - 8));
  painter.alpha((time >> 2) & 1 ? 0.6 : 0.35).use(COLORS.red);
  painter.rect(to.x - half, to.y - 1, half * 2, 5);
  painter
    .alpha(0.25 + 0.4 * share)
    .use(COLORS.outline)
    .rect(to.x - half, to.y - 2, half * 2, 3);
  painter.alpha(1);
}

const drawBlock = (painter, sheets, { x, y, frame }) =>
  drawFxFrame(painter, sheets, { name: 'laterite', frame, x, y, scale: SCALE });

export function drawStandingBlocks(painter, { game, sheets }) {
  for (const block of game.stepBlocks ?? []) {
    if (block.state === 'flies') {
      drawLandingSpot(painter, block);
    } else {
      const frame = isCracking(block) ? CRACKED : WHOLE;
      const shake = isCracking(block) && block.time % 8 < 4 ? 1 : 0;
      drawBlock(painter, sheets, { x: block.x + shake, y: block.y, frame });
    }
  }
}

export function drawFlyingBlocks(painter, { game, sheets }) {
  for (const block of (game.stepBlocks ?? []).filter(({ state }) => state === 'flies')) {
    const frame = Math.floor(block.time / FX_SPRITES.laterite.ticks) % TURNS;
    drawBlock(painter, sheets, { x: Math.round(block.x), y: Math.round(block.y), frame });
  }
}

function drawPiece(painter, sheets, piece) {
  const { context } = painter;
  const bob = Math.round(Math.sin(piece.time * BOB) * 1.4);
  const under = Math.round(sunkShare(piece) * DRIFT_TALL);

  context.save();
  context.beginPath();
  context.rect(Math.round(piece.x) - 40, piece.y - DRIFT_TALL * 2, 80, DRIFT_TALL * 2 + 2);
  context.clip();
  drawFxFrame(painter, sheets, {
    name: 'floodDrift',
    frame: piece.kind,
    x: Math.round(piece.x),
    y: piece.y + 1 + bob + under,
    scale: SCALE,
  });
  context.restore();
}

export function drawFloodDrift(painter, { game, sheets }) {
  const [foam, thin] = FX_COLORS.floodSpout;
  for (const piece of game.floodDrift?.pieces ?? []) {
    drawPiece(painter, sheets, piece);
    const nose = Math.round(piece.x) + 30;
    const lap = (piece.time >> 3) % 3;
    if (piece.time > DRIFT_RISE && !piece.sinking) {
      painter.use(foam).rect(nose - lap, piece.y - 2, 4 + lap, 1);
      painter.use(thin).rect(nose - 2, piece.y - 1, 7 - lap, 1);
    }
  }
}

import { KING_COLORS } from '../../../art/king-colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { inLight } from '../../fx/fine-pixels.js';
import { fillRound } from '../../fx/whole-pixels.js';
import { drawEnemyFrame } from '../enemy-sprites.js';
import { drawDrillSpin } from './draw-drill.js';
import { drawLamps, drawOpenWindow } from './draw-light.js';
import { drawLoose, drawPilot } from './draw-loose.js';
import { drawSigns } from './draw-signs.js';
import { drawValves } from './draw-valves.js';

const SHADOW = { half: 84, tall: 3, alpha: 0.34, least: 0.16 };

// the storm closes in round him, so what burns on him stands out
function drawDark({ context }, { dims, left }) {
  if (dims > 0) {
    context.globalAlpha = Math.round(dims * 10) / 10;
    context.fillStyle = KING_COLORS.shade;
    context.fillRect(Math.round(left) - 40, -40, VIEW_WIDTH + 80, VIEW_HEIGHT + 80);
    context.globalAlpha = 1;
  }
}

function drawShadow({ context }, { boss, x }) {
  const { half, tall, alpha, least } = SHADOW;
  context.globalAlpha = Math.max(least, alpha - boss.duel.up * 0.02);
  context.fillStyle = KING_COLORS.shade;
  fillRound(context, { x, y: boss.y + 1, rx: half - boss.duel.up, ry: tall });
  context.globalAlpha = 1;
}

// `drawFigure` lays him as any raider is laid, with what washes over a body that is struck
export function drawPressureKing(painter, options, { at: placed, drawFigure }) {
  const { fighter: boss, ink, sheets, fxSheets } = options;
  const { duel } = boss;
  if (!duel) {
    return;
  }

  const x = Math.round(placed.x + duel.aside);
  const at = { ...placed, x, y: Math.round(placed.y - duel.up) };
  if (ink) {
    drawEnemyFrame(painter, sheets, { ...at, tint: ink });
    return;
  }

  drawDark(painter, duel);
  if (duel.isHidden) {
    return;
  }

  drawShadow(painter, { boss, x });
  drawSigns(painter, fxSheets, boss);
  drawValves(painter, fxSheets, { boss, at });
  drawFigure(painter, options, at);
  inLight(painter.context, () => drawLamps(painter, { boss, at }));
  drawDrillSpin(painter, { boss, at });
  drawOpenWindow(painter, { boss, at });
  drawLoose(painter, fxSheets, boss);
  drawPilot(painter, fxSheets, boss);
}

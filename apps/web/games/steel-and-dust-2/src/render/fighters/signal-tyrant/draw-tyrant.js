import { SIGNAL_TYRANT_COLORS } from '../../../art/tyrant-colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { drawEnemyFrame } from '../enemy-sprites.js';
import { drawLitBody, readyDarkLamps } from './draw-body.js';
import { drawKeeperEyes, drawShip } from './draw-ship.js';
import { drawComing, drawSigns, drawSignsOver, drawSteam, drawThreads } from './draw-signs.js';

const COLUMN = 8;
const SHADOW_HALF = 44;
const WASH = 0.13;

function drawWash({ context }, { roar, left }) {
  if (roar > 0) {
    context.globalAlpha = WASH * roar;
    context.fillStyle = SIGNAL_TYRANT_COLORS.deep;
    context.fillRect(left - 40, -20, VIEW_WIDTH + 80, VIEW_HEIGHT + 40);
    context.globalAlpha = 1;
  }
}

function drawShadow({ context }, { boss, above, floorAt }) {
  context.globalAlpha = Math.max(0.08, 0.36 - above * 0.003);
  context.fillStyle = SIGNAL_TYRANT_COLORS.shade;
  const from = Math.floor((boss.x - SHADOW_HALF) / COLUMN) * COLUMN;
  for (let x = from; x < boss.x + SHADOW_HALF; x += COLUMN) {
    context.fillRect(x, floorAt(x + COLUMN / 2), COLUMN, 2);
  }

  context.globalAlpha = 1;
}

function drawHim(painter, options, { boss, at, lay }) {
  if (boss.duel.hidden) {
    readyDarkLamps(painter, options.sheets, { at, time: boss.duel.time });
    return;
  }

  drawShadow(painter, { boss, above: boss.duel.above, floorAt: options.floorAt });
  drawLitBody(painter, { sheets: options.sheets, at, boss, lay });
  drawSteam(painter, { boss, y: at.y });
}

export function drawSignalTyrant(painter, options, { at: placed, drawFigure }) {
  const { fighter: boss, ink, sheets } = options;
  const { duel } = boss;
  if (!duel) {
    return;
  }

  const at = { ...placed, x: Math.round(placed.x), y: Math.round(placed.y - duel.above) };
  const lay = ink
    ? () => drawEnemyFrame(painter, sheets, { ...at, tint: ink })
    : () => drawFigure(painter, options, at);

  drawWash(painter, duel);
  drawShip(painter, duel);
  drawKeeperEyes(painter, duel);
  drawSigns(painter, boss);
  drawComing(painter, duel);
  drawHim(painter, options, { boss, at, lay });
  drawThreads(painter, duel);
  drawSignsOver(painter, boss);
}

import { GRAVITY_WARDEN_COLORS } from '../../../art/warden-colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { drawEnemyFrame } from '../enemy-sprites.js';
import { drawLitBody, readyDarkLamps } from './draw-body.js';
import { drawRing } from './draw-ring.js';
import {
  drawBall,
  drawLastLight,
  drawRingOfLight,
  drawSigns,
  drawSignsOver,
} from './draw-signs.js';

const COLUMN = 8;
const REACH = 80;
const SHADOW_HALF = 32;
const SWAYS = 0.055;
const AMBER = 0.14;

function drawAmber({ context }, { amber, left }) {
  if (amber > 0) {
    context.globalAlpha = AMBER * amber;
    context.fillStyle = GRAVITY_WARDEN_COLORS.ember;
    context.fillRect(left - 40, -20, VIEW_WIDTH + 80, VIEW_HEIGHT + 40);
    context.globalAlpha = 1;
  }
}

// under him on every step of the floor, fainter the higher he hangs
function drawShadow({ context }, { boss, above, floorAt }) {
  context.globalAlpha = Math.max(0.1, 0.36 - above * 0.004);
  context.fillStyle = GRAVITY_WARDEN_COLORS.shade;
  const from = Math.floor((boss.x - SHADOW_HALF) / COLUMN) * COLUMN;
  for (let x = from; x < boss.x + SHADOW_HALF; x += COLUMN) {
    context.fillRect(x, floorAt(x + COLUMN / 2), COLUMN, 2);
  }

  context.globalAlpha = 1;
}

// where the floor is higher than the row he hangs on, what of him is under it is behind it
function drawOverFloor({ context }, { boss, row, floorAt }, draw) {
  const from = Math.floor((boss.x - REACH) / COLUMN) * COLUMN;
  const columns = Array.from({ length: (REACH * 2) / COLUMN + 1 }, (_, i) => from + i * COLUMN);
  if (columns.every((x) => floorAt(x + COLUMN / 2) >= row)) {
    draw();
    return;
  }

  context.save();
  context.beginPath();
  for (const x of columns) {
    context.rect(x, -REACH * 2, COLUMN, floorAt(x + COLUMN / 2) + REACH * 2);
  }

  context.clip();
  draw();
  context.restore();
}

function drawAll(painter, { fxSheets, sheets }, { boss, at, lay }) {
  drawRing(painter, fxSheets, { boss, isBefore: false });
  if (!boss.duel.hidden) {
    drawLitBody(painter, { sheets, at, boss, lay });
    drawBall(painter, fxSheets, boss.duel);
  }

  drawRing(painter, fxSheets, { boss, isBefore: true });
}

export function drawGravityWarden(painter, options, { at: placed, drawFigure }) {
  const { fighter: boss, ink, sheets, floorAt } = options;
  const { duel } = boss;
  if (!duel) {
    return;
  }

  const { above = 0, sway, time } = duel;
  const y = Math.round(placed.y - above + Math.sin(time * SWAYS) * sway);
  const at = { ...placed, x: Math.round(placed.x), y };
  const lay = ink
    ? () => drawEnemyFrame(painter, sheets, { ...at, tint: ink })
    : () => drawFigure(painter, options, at);

  drawAmber(painter, duel);
  drawSigns(painter, boss);
  if (duel.hidden) {
    readyDarkLamps(painter, sheets, { at, time });
  } else {
    drawShadow(painter, { boss, above, floorAt });
  }

  // in his coming the pieces of his ring rise from behind it
  const row = above > 0 ? Infinity : at.y;
  drawOverFloor(painter, { boss, row, floorAt }, () =>
    drawAll(painter, options, { boss, at, lay }),
  );
  drawRingOfLight(painter, { boss, y, floor: floorAt(at.x) });
  drawSignsOver(painter, boss);
  drawLastLight(painter, options.fxSheets, duel);
}

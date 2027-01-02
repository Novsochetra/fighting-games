import { PRISM_HUNTER_COLORS } from '../../../art/hunter-colors.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';
import { ellipseRows, fillRows } from '../../fx/fine-pixels.js';
import { drawFloorCracks } from '../../fx/prism-hunter-cracks.js';
import {
  drawBeam,
  drawCharge,
  drawMuzzle,
  drawThread,
  drawTurns,
} from '../../fx/prism-hunter-light.js';
import { drawEnemyFrame } from '../enemy-sprites.js';
import { drawCage } from './draw-cage.js';
import { drawFan, drawHeat } from './draw-glow.js';
import { drawMirrors } from './draw-mirrors.js';

const SHADOW = { rx: 40, ry: 2.5 };

function drawShadow({ context }, { boss, floor }) {
  const { above } = boss.duel;
  const near = Math.max(0.3, 1 - above / 200);
  context.globalAlpha = 0.34 * near;
  context.fillStyle = PRISM_HUNTER_COLORS.shade;
  fillRows(context, { x: boss.x, y: floor + 1, rows: ellipseRows(SHADOW.rx * near, SHADOW.ry) });
  context.globalAlpha = 1;
}

function drawSigns(painter, sheets, { legs, share, charges, tick }) {
  legs.forEach((leg) => drawThread(painter, sheets, { leg, share, tick }));
  if (charges) {
    drawCharge(painter, sheets, { legs, share });
  }
}

function drawLight(painter, sheets, { boss, floor }) {
  const { light, lines, time: tick } = boss.duel;
  if (lines) {
    drawSigns(painter, sheets, { ...lines, tick });
  }

  if (light?.stage === 'line') {
    drawSigns(painter, sheets, { ...light, tick });
  } else if (light) {
    drawBeam(painter, sheets, { ...light, tick });
  }

  if (light?.stage === 'burns') {
    drawTurns(painter, sheets, { ...light, floor, tick });
    drawMuzzle(painter, sheets, { ...light, tick });
  }
}

function drawPlates(painter, sheets, { duel, facing }) {
  for (const { i, x, y } of duel.plates ?? []) {
    drawFxFrame(painter, sheets, { name: 'hunterPlates', frame: i, x, y, facing: -facing });
  }
}

export function drawPrismHunter(painter, options, { at: placed, drawFigure }) {
  const { fighter: boss, ink, sheets, fxSheets } = options;
  const { duel } = boss;
  if (!duel) {
    return;
  }

  const at = { ...placed, x: Math.round(placed.x), y: Math.round(placed.y - duel.above) };
  drawShadow(painter, { boss, floor: placed.y });
  duel.marks.forEach((mark) => drawFloorCracks(painter, fxSheets, { ...mark, tick: duel.time }));
  drawFan(painter, fxSheets, { boss, at });
  drawHeat(painter, fxSheets, { boss, at });
  drawMirrors(painter, fxSheets, { boss, beside: true });
  if (ink) {
    drawEnemyFrame(painter, sheets, { ...at, tint: ink });
  } else {
    drawFigure(painter, options, at);
  }

  drawPlates(painter, fxSheets, boss);
  drawCage(painter, fxSheets, duel);
  drawMirrors(painter, fxSheets, { boss, beside: false });
  drawLight(painter, fxSheets, { boss, floor: placed.y });
}

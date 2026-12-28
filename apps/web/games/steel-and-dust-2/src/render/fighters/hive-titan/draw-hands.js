import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { HIVE_TITAN_JETS } from '../../../data/enemies/hive-titan-sheet.js';
import { clamp } from '../../../lib/math.js';
import { PIXEL, ellipseRows, fillRows } from '../../fx/fine-pixels.js';
import { drawPart } from './draw-face.js';
import { drawClawLight } from './draw-glow.js';
import { drawJet } from './draw-jet.js';

const DRIVEN = 2.4;

function drawShadow(painter, hand, floor) {
  const up = floor - hand.y;
  const half = clamp(16 + up * 0.14, 15, 25);
  painter.alpha(clamp(0.5 - up * 0.004, 0.2, 0.5));
  painter.context.fillStyle = HIVE_TITAN_COLORS.shade;
  fillRows(painter.context, { x: hand.x, y: floor + 1, rows: ellipseRows(half, 1.5) });
  painter.alpha(1);
}

const isLit = ({ frame: [strip, index] }) => strip === 'palm' || (strip === 'limp' && index === 1);

function drawThruster(painter, sheets, { hand, duel }) {
  const [strip, index] = hand.frame;
  const jet = HIVE_TITAN_JETS[strip][index];
  if (!jet) {
    return;
  }

  drawJet(painter, sheets, {
    x: hand.x + hand.side * jet.x * PIXEL,
    y: hand.y + jet.y * PIXEL,
    way: jet.way,
    time: duel.time + hand.side * 3,
    floor: duel.floor,
    full: Math.hypot(hand.dx, hand.dy) > DRIVEN || strip === 'lean',
    facing: hand.side,
  });
}

function drawHand(painter, { view, boss, hand }) {
  const { duel } = boss;
  drawShadow(painter, hand, duel.floor);
  drawThruster(painter, view.fxSheets, { hand, duel });
  drawPart(painter, view.enemySheets, { boss, part: hand, facing: hand.side });
  if (isLit(hand)) {
    drawClawLight(painter, hand, duel);
  }
}

export function drawHands(painter, { view, boss }) {
  for (const hand of boss.duel.hands.filter(({ frame, gone }) => frame && !gone)) {
    drawHand(painter, { view, boss, hand });
  }
}

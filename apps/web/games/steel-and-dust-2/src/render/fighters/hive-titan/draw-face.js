import { COLORS } from '../../../art/colors.js';
import { drawEnemyFrame } from '../enemy-sprites.js';
import { drawThroatLight } from './draw-glow.js';
import { drawJet } from './draw-jet.js';

const SHEET = 'hiveTitan';
const FLASH = 0.24;
// the thruster under his jaw, from the middle of his throat
const VENT_UNDER = 31;
const RISING = -0.4;

const flashOf = ({ flashTime, armorFlash }) => {
  if (flashTime > 0) {
    return COLORS.white;
  }

  return armorFlash > 0 ? COLORS.gold : null;
};

export function drawPart(painter, sheets, { boss, part, facing = 1 }) {
  const at = { id: SHEET, frame: part.frame, x: part.x, y: part.y, facing };
  drawEnemyFrame(painter, sheets, at);
  const tint = boss.duel.met === part ? flashOf(boss) : null;
  if (tint) {
    painter.alpha(FLASH);
    drawEnemyFrame(painter, sheets, { ...at, tint });
    painter.alpha(1);
  }
}

const isOut = ({ frame: [strip] }) => strip === 'hurt';

export function drawFace(painter, { view, boss }) {
  const { face, time, comes, floor } = boss.duel;
  if (!face.frame || face.gone) {
    return;
  }

  if (!isOut(face)) {
    const at = { x: face.x, y: face.y + VENT_UNDER, floor };
    drawJet(painter, view.fxSheets, { ...at, way: 'Down', time, full: comes || face.dy < RISING });
  }

  drawPart(painter, view.enemySheets, { boss, part: face });
  drawThroatLight(painter, face, time);
}

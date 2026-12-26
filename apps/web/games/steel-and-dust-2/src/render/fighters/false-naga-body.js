import { COLORS } from '../../art/colors.js';
import { drawEnemyFrame } from './enemy-sprites.js';

// one of its own pixels out on every side
const RIM = [
  [-1, 0],
  [1, 0],
  [0, -1],
  [0, 1],
];
const FLASH_UNTIL = 2;
const FLASH = 0.55;

function drawRim(painter, sheets, { at, tint }) {
  for (const [dx, dy] of RIM) {
    drawEnemyFrame(painter, sheets, { ...at, x: at.x + dx, y: at.y + dy, tint });
  }
}

function drawBlended(painter, sheets, { at, tint, alpha, blend }) {
  const { context } = painter;
  context.save();
  context.globalCompositeOperation = blend;
  painter.alpha(alpha);
  drawEnemyFrame(painter, sheets, { ...at, tint });
  context.restore();
}

// a blow lights up its bone and its light and leaves its cables as dark as they are: white laid on as
// an overlay adds nothing to black
const LIT = { tint: COLORS.white, alpha: FLASH, blend: 'overlay' };

const tintOf = ({ color, alpha, blend = 'multiply' }) => ({ tint: color, alpha, blend });

export function drawFalseNagaBody(painter, sheets, { fighter, at, zoneTint }) {
  if (zoneTint?.rim) {
    drawRim(painter, sheets, { at, tint: zoneTint.rim });
  }

  drawEnemyFrame(painter, sheets, { ...at, tint: null });
  if (zoneTint) {
    drawBlended(painter, sheets, { at, ...tintOf(zoneTint) });
  }

  if (fighter.flashTime > FLASH_UNTIL) {
    drawBlended(painter, sheets, { at, ...LIT });
  }
}

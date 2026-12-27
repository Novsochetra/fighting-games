import { drawShade } from '../fx/krut-shadow.js';

// the dark his talons press on the stone he stands on: it lies on the stone's own rim, two rows over his soles
const UP = 2;
const PRESSES = 0.72;

export function drawFooting(painter, sheets, { fighter }) {
  const { state, move, ai, x, y } = fighter;
  if (state === 'attack' && move.onStone && !ai.hangs) {
    drawShade(painter, sheets, { name: 'krutPerchShade', x, y: y - UP, alpha: PRESSES });
  }
}

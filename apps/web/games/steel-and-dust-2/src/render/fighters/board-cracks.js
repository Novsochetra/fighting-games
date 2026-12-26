import { crackStrip, wearOf } from '../../data/enemies/board-wear.js';
import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { drawEnemyFrame } from './enemy-sprites.js';

// the cracks a bow board has taken lie over its bearer frame for frame; a strip that shows no face of
// the board has none
export function drawBoardCracks(painter, sheets, { hits, at }) {
  const [strip, index] = at.frame;
  const cracks = crackStrip(wearOf(hits), strip);
  if (ENEMY_SPRITES[at.id].strips[cracks]) {
    drawEnemyFrame(painter, sheets, { ...at, frame: [cracks, index] });
  }
}

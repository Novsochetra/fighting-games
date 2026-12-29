import { RING_PIECES, placeOf } from '../../../sim/bosses/gravity-warden/ring.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';

// the nearest piece is the greatest, and those behind him are small: never the last, a crumb of a piece
const FRAMES = 5;

const frameOf = (depth) => Math.round(((1 - depth) / 2) * (FRAMES - 1));

export function drawRing(painter, sheets, { boss, isBefore }) {
  const { pieces } = boss.duel.ring;
  for (let i = 0; i < RING_PIECES; i++) {
    const { x, y, depth } = placeOf(boss, pieces[i]);
    if (depth > 0 === isBefore) {
      const facing = x < boss.x ? 1 : -1;
      drawFxFrame(painter, sheets, {
        ...{ name: 'wardenRing', frame: frameOf(depth), facing },
        ...{ x: Math.round(x), y: Math.round(y) },
      });
    }
  }
}

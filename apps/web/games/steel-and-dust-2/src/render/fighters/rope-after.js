import { LANDING_DUST } from '../../art/hanger-colors.js';
import { PIXEL, snap } from '../fx/fine-pixels.js';

// the end of the rope he has let go of, over his feet, and how far it swings
const LEFT_AT = 30;
const SWING = 4;
const SWING_TICKS = 4;
const PIECE = 6;
const GRIT = 5;
const GRIT_FALL = 26;
const RING_TICKS = 12;

// freed of his weight the rope swings, most at its end, and dies down
function drawSwinging(painter, fighter, { end, braid }) {
  const { moveTime, move } = fighter;
  const left = Math.max(0, 1 - moveTime / (move.startup + move.active + move.recovery));
  const swing = Math.sin(moveTime / SWING_TICKS) * SWING * left;

  for (let y = fighter.ropeTop; y < end; y += PIECE) {
    const share = (y - fighter.ropeTop) / Math.max(1, end - fighter.ropeTop);

    braid(painter, fighter.x + swing * share, y, Math.min(end, y + PIECE));
  }
}

function drawDustRing(painter, fighter) {
  const age = fighter.moveTime;
  if (age >= RING_TICKS) {
    return;
  }

  const reach = 8 + age * 1.8;
  const size = (age < RING_TICKS / 2 ? 3 : 2) * PIXEL * 2;
  for (const side of [-1, 1]) {
    for (const [out, up] of [
      [1, 0],
      [0.72, 2],
      [0.45, 1],
    ]) {
      const x = snap(fighter.x + side * reach * out);
      const y = snap(fighter.y - up - size);

      painter.use(LANDING_DUST.shade).rect(x, y + PIXEL, size, size);
      painter.use(LANDING_DUST.puff).rect(x, y, size - PIXEL, size - PIXEL);
    }
  }
}

// `braid` draws a length of rope (roof-rope.js)
export function drawLetGo(painter, fighter, braid) {
  drawSwinging(painter, fighter, { end: fighter.y - LEFT_AT, braid });
  drawDustRing(painter, fighter);
}

export function drawGrit(painter, fighter) {
  for (let i = 0; i < GRIT; i++) {
    const fallen = (fighter.animTime * 2 + i * 11) % GRIT_FALL;
    const x = snap(fighter.x + ((i * 5) % 7) - 3);
    const y = snap(fighter.y - 34 + fallen + i * 3);

    painter.use(i % 2 ? LANDING_DUST.puff : LANDING_DUST.shade).rect(x, y, PIXEL, PIXEL * 2);
  }
}

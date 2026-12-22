import { TOPPLE } from '../../data/topples.js';
import { clamp } from '../../lib/math.js';

// a wall leans out over whoever stands at its foot from its crown down: what is still nearer its foot
// than that is behind him, so it never jumps from behind him to before him in one frame. It is over him
// from end to end this far into the time it falls for
const OVER_BY = 0.6;
const STARTS = 2;
const REACH = 240;
const UNDER = 60;

export function overShare({ state, time }) {
  return state === 'falling' ? clamp((time - STARTS) / (TOPPLE.fall * OVER_BY), 0, 1) : 0;
}

// only what is `from` or more along it from its foot is drawn, its edge stepped row by row across it so
// that it stays on the pixels
export function insideCrown(context, { x, y, direction, degrees, tall, from }, draw) {
  const turn = (degrees * Math.PI) / 180;

  context.save();
  context.beginPath();
  for (let up = tall; up > -UNDER; up--) {
    const out = Math.max(-REACH, Math.ceil((from - up * Math.cos(turn)) / Math.sin(turn)));
    if (out < REACH) {
      context.rect(direction > 0 ? x + out : x - REACH, y - up, REACH - out, 1);
    }
  }

  context.clip();
  draw();
  context.restore();
}

export function overFighters(context, { topple, tall, degrees }, draw) {
  const share = overShare(topple);
  if (share >= 1) {
    draw();

    return;
  }

  const { x, y, direction } = topple;
  insideCrown(context, { x, y, direction, degrees, tall, from: tall * (1 - share) }, draw);
}

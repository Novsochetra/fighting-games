import { smooth } from '../sim/core.js';
import { along, between, minus, size, unit } from '../land/vectors.js';

const BODY = 0.45;
const NEAREST = 0.25;
const TOO_CLOSE = 1.25;
const EASE_BACK = 9;

// a camera comes in at once, as rock would hide the player, and goes back out slowly
export const grownTo = (most, was, step) => Math.min(most, (was ?? most) + step);

export function caveChase(space, { eyes, wanted, aim }, { room, dt }) {
  const way = minus(wanted, eyes);
  const back = unit(way);
  const far = space.reachAlong(eyes, back, { most: size(way), body: BODY });
  const now = grownTo(far, room, dt * EASE_BACK);

  const at = space.abovePool(eyes, along(eyes, back, Math.max(NEAREST, now)));
  const look = between(aim, along(eyes, back, -2), smooth(4, 1, now));

  return { at, look, room: now, isClose: now < TOO_CLOSE };
}

import { clamp } from '../../lib/math.js';

// how fast a flier eases to the row he holds, and the most he covers in a tick
const EASE = 0.16;
const FASTEST = 3;

// a flier holds a row of his own over the floor (`hover`, a row of the screen) and is not `airborne`,
// which would drop him and his armor; struck out of the air he falls like anyone
export const isHovering = (fighter) => Number.isFinite(fighter.hover) && !fighter.airborne;

// the speed that eases him to his row, in place of gravity
export function holdRow(fighter) {
  fighter.vy = clamp((fighter.hover - fighter.y) * EASE, -FASTEST, FASTEST);
}

// struck again and again he is thrown no higher than the row his type gives him (`highest`)
export function keepUnder(fighter) {
  const { highest } = fighter.def?.flies ?? {};
  if (highest && fighter.airborne) {
    fighter.vy = Math.max(fighter.vy, Math.min(0, highest - fighter.y));
  }
}

export function takeRow(fighter, y) {
  Object.assign(fighter, { y, hover: y, vy: 0, airborne: false });
}

export function comeToGround(fighter) {
  fighter.hover = null;
}

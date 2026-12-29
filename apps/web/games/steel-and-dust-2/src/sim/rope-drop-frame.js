import { play } from './strip-play.js';

// one that hangs head down turns over as he lets go; with no rope over him he only leaps
const TURN_TICKS = 7;

export function droppingFrame(fighter, sprite) {
  const { turnStrip, airStrip, dropStrip } = fighter.def;
  if (turnStrip && (fighter.ropeTop === null || fighter.ropeTop === undefined)) {
    return [airStrip, 1];
  }

  if (turnStrip && fighter.animTime - (fighter.letGoAt ?? -TURN_TICKS) < TURN_TICKS) {
    return [turnStrip, 0];
  }

  return play(fighter, sprite, [dropStrip, 8, true]);
}

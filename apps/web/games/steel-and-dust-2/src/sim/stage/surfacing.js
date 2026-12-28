import { screenEdges } from '../fighters/arena-bounds.js';

// a boss who lives in the water rises out of it in front of the deck, well inside the screen, rather
// than crawling in over the wall that closes the road at the screen's edge; nothing can strike him
// until he is up
export const SURFACE_TICKS = 36;
// he comes up where a walk in from the screen's right edge would have ended, all of him a little
// inside it and his jaws well clear of the hero coming in from the left
const SURFACE_IN = 12;

export function surfaceSpot(game, { halfWidth, scale }) {
  return screenEdges(game).right - halfWidth * scale - SURFACE_IN;
}

export function startSurfacing(game, enemy) {
  const surfacing = enemy.def?.surfaces?.ticks ?? SURFACE_TICKS;
  Object.assign(enemy, { surfacing, state: 'idle', facing: -1 });
  if (!enemy.def?.surfaces?.quiet) {
    game.io.sfx('splash', false, { x: enemy.x });
  }
}

export function riseFromWater(fighter) {
  if (!(fighter.surfacing > 0)) {
    return false;
  }

  fighter.surfacing--;

  return true;
}

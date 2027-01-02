import { screenEdges } from '../fighters/arena-bounds.js';

// a boss who lives in the water rises out of it well inside the screen, where a walk in from its right edge
// would have ended, all of him a little inside it; nothing can strike him until he is up
const SURFACE_IN = 12;

export function surfaceSpot(game, { halfWidth, scale }) {
  return screenEdges(game).right - halfWidth * scale - SURFACE_IN;
}

export function startSurfacing(game, enemy) {
  const { ticks, quiet } = enemy.def.surfaces;
  Object.assign(enemy, { surfacing: ticks, state: 'idle', facing: -1 });
  if (!quiet) {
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

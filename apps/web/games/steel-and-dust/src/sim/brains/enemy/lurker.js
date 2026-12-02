import { arenaBounds } from '../../fighters/arena-bounds.js';
import { standStill, walk } from './movement.js';

// he is held this close to the edge of the arena: a step back from there would only walk him on the
// spot, his tail already at the edge
const AT_EDGE = 1;

function atEdgeBehind(game, boss) {
  const bounds = arenaBounds(game, boss);

  return boss.facing > 0 ? boss.x - bounds.min <= AT_EDGE : bounds.max - boss.x <= AT_EDGE;
}

// a lurker keeps the length of a rush between him and the hero, as a bull does: he backs off a hero
// who comes close and closes on one far away, but with his tail at the edge of the arena he lies
// still where he is instead of walking on the spot
export function lurker(boss, { game, distance, pace }) {
  if (distance > 170) {
    walk(boss, 1, pace);
  } else if (distance < 70 && !atEdgeBehind(game, boss)) {
    walk(boss, -1, 0.7 * pace);
  } else {
    standStill(boss);
  }
}

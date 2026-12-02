import { startMove } from '../../fighters/actions.js';
import { escapeWithLoot, isAtTheEdge, pieceToSteal } from '../../items/loot-carry.js';
import { walk } from './movement.js';
import { heroNear } from '../../coop/heroes.js';

const CLOSE_ENOUGH = 5;
const RUN = 1.25;

function flee(game, thief) {
  thief.facing = thief.x >= heroNear(game, thief.x).x ? 1 : -1;
  if (isAtTheEdge(game, thief)) {
    escapeWithLoot(game, thief);
    return;
  }

  walk(thief, 1, RUN);
}

// the Thief Monkey goes for whatever loot lies on the road before it goes for the hero; it fights
// only when there is nothing to take (melee.js)
export function thinkThief(game, thief) {
  if (thief.ai.loot) {
    flee(game, thief);
    return true;
  }

  const piece = pieceToSteal(game, thief);
  if (!piece) {
    return false;
  }

  const gap = piece.x - thief.x;
  thief.facing = gap >= 0 ? 1 : -1;
  if (Math.abs(gap) <= CLOSE_ENOUGH) {
    startMove(game, thief, 'steal');
  } else {
    walk(thief, 1, RUN);
  }

  return true;
}

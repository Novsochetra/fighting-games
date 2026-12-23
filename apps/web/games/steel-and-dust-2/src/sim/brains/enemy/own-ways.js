import { holdTheFront } from './bearer.js';
import { tryClimb } from './climb.js';
import { getInLine } from './get-in-line.js';
import { trySawing } from './saw.js';
import { fleesHerLight } from './spooked.js';
import { overStakes } from './stakes.js';
import { tryVault } from './vault.js';

// [the field of a raider's type, what he does before he thinks of climbing or fighting]
const OWN_WAYS = [
  ['vaults', tryVault],
  ['sawMove', trySawing],
  ['slowTurn', holdTheFront],
];

// a raider with a trade of his own goes about that first, unless he runs from her light or stakes are in
// his way; it returns true when one of these, or a climb, was what he did with the tick
export function takeOwnWay(game, raider, situation) {
  if (fleesHerLight(game, raider) || overStakes(game, raider)) {
    return true;
  }

  const [, ownWay] = OWN_WAYS.find(([field]) => raider.def[field]) ?? [];

  return (
    Boolean(ownWay?.(game, raider, situation)) ||
    tryClimb(game, raider) ||
    getInLine(game, raider, situation)
  );
}

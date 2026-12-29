import { tryBreakingSpan } from './beat-spans.js';
import { tryClimb } from './climb.js';
import { tryComeDown } from './come-down.js';
import { comeIn } from './come-in.js';
import { tryFlank } from './flank.js';
import { getInLine } from './get-in-line.js';
import { tryRopeAway } from './hanger.js';
import { fleesHerLight } from './spooked.js';
import { overStakes } from './stakes.js';
import { stepOffTwin } from './twins.js';
import { tryVault } from './vault.js';

// [the field of a raider's type, what he does before he thinks of climbing or fighting]
const OWN_WAYS = [
  ['vaults', tryVault],
  ['spanMove', tryBreakingSpan],
  ['roofRope', tryRopeAway],
];

const changesPlace = (game, raider, distance) =>
  comeIn(game, raider, distance) || tryFlank(game, raider) || stepOffTwin(game, raider);

// a raider with a trade of his own goes about that first, unless he runs from her light or stakes are in
// his way; it returns true when one of these, a climb or a change of place was what he did with the tick
export function takeOwnWay(game, raider, situation) {
  if (fleesHerLight(game, raider) || overStakes(game, raider)) {
    return true;
  }

  const [, ownWay] = OWN_WAYS.find(([field]) => raider.def[field]) ?? [];

  return (
    Boolean(ownWay?.(game, raider, situation)) ||
    tryComeDown(game, raider) ||
    tryClimb(game, raider) ||
    getInLine(game, raider, situation) ||
    changesPlace(game, raider, situation.distance)
  );
}

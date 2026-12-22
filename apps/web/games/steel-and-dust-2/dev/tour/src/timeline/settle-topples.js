import { toppleSpan } from '../../../../src/data/topples.js';
import { startleTells } from '../../../../src/sim/hazards/covers.js';
import { createTopples, deckOf, toppleDecks } from '../../../../src/sim/hazards/topples.js';

const LONG_AGO = 9999;

function layDown(game, topple) {
  topple.shores.forEach((shore) => Object.assign(shore, { standing: false, time: LONG_AGO }));
  Object.assign(topple, { state: 'down', time: 0, guard: 0 });
  game.terrain.platforms.push(deckOf(topple));
  // the birds on what it fell over flew off back then
  startleTells({ ...game, tickCount: -LONG_AGO }, toppleSpan(topple));
}

const isSameDeck = (deck) => (other) =>
  other.kind === deck.kind && other.x === deck.x && other.y === deck.y;

function liftAway(platforms, deck) {
  const at = platforms.findIndex(isSameDeck(deck));
  if (at >= 0) {
    platforms.splice(at, 1);
  }
}

// he would have felled the bridges behind him on his way to x; what leaves no bridge (a pier to drop
// on a boss) always waits for him
export function settleTopples(game, mission, x) {
  if (!mission.topples?.length) {
    return;
  }

  toppleDecks(game.topples).forEach((deck) => liftAway(game.terrain.platforms, deck));
  game.topples = createTopples(mission.topples);
  game.topples
    .filter((topple) => topple.deck && toppleSpan(topple).to < x)
    .forEach((topple) => layDown(game, topple));
}

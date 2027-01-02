import { FLOAT } from '../../data/flood.js';
import { surfaceAt } from '../../data/missions/floods.js';

const isFloating = (deck) => deck.floats !== undefined;

// a deck that floats (`floats`, how far its walking line is over the water) keeps a place of its own
// each run, as the water lifts it; the road's own list is never written to
export function floatingDecks(platforms) {
  return platforms.map((deck) =>
    isFloating(deck) ? { ...deck, afloat: true, dip: 0, stood: 0 } : deck,
  );
}

const over = (deck, { x }) => x >= deck.x && x <= deck.x + deck.width;

const standsOn = (deck, fighter) =>
  !fighter.airborne && fighter.y === deck.y && over(deck, fighter);

// one that gives under a weight (`sinks`, the ticks it bears one) goes down till it is let go, and
// comes up again by itself, so the way over it is never lost
function settle(deck, laden) {
  if (deck.sinks === undefined) {
    return;
  }

  deck.stood = laden ? deck.stood + 1 : 0;
  const dip = deck.dip + (deck.stood > deck.sinks ? FLOAT.sinkSpeed : -FLOAT.riseSpeed);
  deck.dip = Math.min(deck.floats + FLOAT.under, Math.max(0, dip));
}

// whoever stands on it goes with it, and a body just about to land on it is not passed by
export function moveTo(deck, y, fighters) {
  for (const fighter of fighters) {
    const landing = fighter.airborne && fighter.y > y && fighter.y <= deck.y;
    if (standsOn(deck, fighter) || (landing && over(deck, fighter))) {
      fighter.y = y;
    }
  }

  deck.y = y;
}

const lineOf = (terrain, deck) =>
  surfaceAt(terrain, deck.x + deck.width / 2) - deck.floats + Math.round(deck.dip);

export function rideDecks(game) {
  const { terrain, fighters } = game;
  for (const deck of terrain.platforms.filter(isFloating)) {
    settle(
      deck,
      fighters.some((fighter) => standsOn(deck, fighter)),
    );

    const y = lineOf(terrain, deck);
    if (y !== deck.y) {
      moveTo(deck, y, fighters);
    }
  }
}

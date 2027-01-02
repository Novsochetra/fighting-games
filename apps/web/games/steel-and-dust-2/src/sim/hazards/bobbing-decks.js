import { bobOf } from '../../data/bob.js';
import { moveTo } from './flood-decks.js';

// a box lies this little at most off a boat's boards before they first lift it
const NEAR_BOARDS = 4;

const isBobbing = ({ bob }) => Boolean(bob);
// a boat the hero rides is a deck too, and may have a `bob` of its own that is not this one
const isMoored = ({ stillY }) => stillY !== undefined;

// a deck on a boat keeps a place of its own each run; the road's own list is never written to
export function bobbingDecks(platforms) {
  if (!platforms.some(isBobbing)) {
    return platforms;
  }

  return platforms.map((deck) => (isBobbing(deck) ? { ...deck, stillY: deck.y } : deck));
}

const liesOn = (deck, { x, y }) =>
  x >= deck.x && x <= deck.x + deck.width && Math.abs(y - deck.y) <= NEAR_BOARDS;

function carry(deck, boxes) {
  for (const box of boxes) {
    if (liesOn(deck, box)) {
      box.y = deck.y;
    }
  }
}

// `bobTick` is the tick the boats lie at, for their pictures: both wait while the world does
export function bobDecks(game) {
  const { terrain, tickCount, fighters, crates, breakables } = game;
  const decks = terrain.platforms.filter(isMoored);
  if (!decks.length) {
    return;
  }

  game.bobTick = tickCount;
  for (const deck of decks) {
    const y = deck.stillY + bobOf(deck, tickCount);
    if (y !== deck.y) {
      moveTo(deck, y, fighters);
    }

    carry(deck, crates);
    carry(deck, breakables);
  }
}

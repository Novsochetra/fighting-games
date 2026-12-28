import { VIEW_WIDTH } from '../../config.js';

const onDeck = (deck, fighter) =>
  !fighter.airborne &&
  fighter.y === deck.y &&
  fighter.x >= deck.x &&
  fighter.x <= deck.x + deck.width;

// a platform may show a picture that is not its kind's (`art`), its kind being what the game knows it by
const pictureFor = (decks, deck) => decks?.[deck.art ?? deck.kind];

// a lift's carrier left where it arrived (`ride`) is drawn by the ride instead
export const decksInView = ({ terrain, decks, cameraX }) =>
  terrain.platforms
    .filter((deck) => deck.x + deck.width > cameraX - 64 && deck.x < cameraX + VIEW_WIDTH + 64)
    .map((deck) => ({ deck, art: pictureFor(decks, deck) }))
    .filter(({ art }) => art?.ready && !art.ride);

// a picture lies centred on its deck's span, its walk row on the deck's surface; a hanging one sinks a
// little while someone stands on it
export function deckSpot(deck, { art, fighters }) {
  const sink = art.sink && fighters.some((fighter) => onDeck(deck, fighter)) ? art.sink : 0;

  return {
    left: Math.round(deck.x + (deck.width - art.image.width) / 2),
    top: deck.y - art.walk + sink,
  };
}

export function drawDecks(painter, { terrain, decks, cameraX, fighters }) {
  for (const { deck, art } of decksInView({ terrain, decks, cameraX })) {
    drawDeck(painter.context, { art, ...deckSpot(deck, { art, fighters }), hung: deck.hung });
  }
}

function drawDeck(context, { art, left, top, hung }) {
  const { image } = art;
  const from = hung ? Math.max(0, art.walk - hung) : 0;
  if (!from) {
    context.drawImage(image, left, top);

    return;
  }

  const height = image.height - from;
  context.drawImage(image, 0, from, image.width, height, left, top + from, image.width, height);
}

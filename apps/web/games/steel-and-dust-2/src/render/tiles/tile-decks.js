import { VIEW_WIDTH } from '../../config.js';

const onDeck = (deck, fighter) =>
  !fighter.airborne &&
  fighter.y === deck.y &&
  fighter.x >= deck.x &&
  fighter.x <= deck.x + deck.width;

// a platform may show a picture that is not its kind's (`art`), its kind being what the game knows it by
const pictureFor = (decks, deck) => decks?.[deck.art ?? deck.kind];

// a deck drawn from a picture (a root bridge, a hanging stone), centred on its span, its walk row
// on its surface; a hanging one sinks a little while someone stands on it; a lift's carrier left
// where it arrived (`ride`) is drawn by the ride instead
export function drawDecks(painter, { terrain, decks, cameraX, fighters }) {
  for (const deck of terrain.platforms) {
    const art = pictureFor(decks, deck);
    const inView = deck.x + deck.width > cameraX - 64 && deck.x < cameraX + VIEW_WIDTH + 64;
    if (art?.ready && inView && !art.ride) {
      const sink = art.sink && fighters.some((fighter) => onDeck(deck, fighter)) ? art.sink : 0;
      const left = Math.round(deck.x + (deck.width - art.image.width) / 2);
      drawDeck(painter.context, { art, left, top: deck.y - art.walk + sink, hung: deck.hung });
    }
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

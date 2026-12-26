import { BOAT_KINDS } from '../../data/boats.js';

// a roof over part of a deck (`roofs`: [from the deck's left end, width, rise, more]) is a deck of its own,
// fought on as a roof over a road is, and it sails with its boat; a boat in from ahead is turned
// round, her roof with her
function roofsOf({ kind, x, y, side = 0 }) {
  const { roofs = [], width: deck } = BOAT_KINDS[kind] ?? {};

  return roofs.map(([left, width, rise, more]) => ({
    x: x + (side > 0 ? deck - left - width : left),
    y: y - rise,
    width,
    roof: true,
    ...more,
  }));
}

export function roofed(boat) {
  const roofs = roofsOf(boat);

  return { ...boat, ...(roofs.length && { roofs }) };
}

export const decksOf = (boat) => [boat, ...(boat.roofs ?? [])];

// nobody stands on a boat that is going: her deck and her roofs are taken out of the road
export function takeDecks(game, boat) {
  const decks = decksOf(boat);
  const { platforms } = game.terrain;
  for (const deck of decks.filter((one) => platforms.includes(one))) {
    platforms.splice(platforms.indexOf(deck), 1);
  }
}

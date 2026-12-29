import { HANGER } from '../../data/roof-hanger.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { floorBelow, groundAt, waterAt } from './terrain.js';

const spans = (from, to, x) => x >= from && x <= to;

function undersides(terrain, x) {
  const blocks = (terrain.ceilings ?? []).filter(({ from, to }) => spans(from, to, x));
  const decks = terrain.platforms.filter((deck) => spans(deck.x, deck.x + deck.width, x));

  return [
    ...blocks.map(({ bottom }) => bottom),
    ...decks.map((deck) => deck.y + (deck.depth ?? HANGER.deckDepth)),
  ];
}

// the underside of the roof or deck next over a floor at `floor`, or null where the sky is open or
// there is no room to hang
export function roofOver(terrain, x, floor) {
  const over = undersides(terrain, x).filter((under) => under < floor);
  const lowest = Math.max(...over);

  return over.length && floor - lowest >= HANGER.headroom ? lowest : null;
}

// the first of the columns `offsets` from `around`, on screen, with a roof to hang under over dry
// floor, sought from `level` down
export function roofedSpot(game, { around, offsets, level = -Infinity }) {
  const { terrain } = game;
  const { left, right } = screenEdges(game);

  for (const x of offsets.map((offset) => around + offset)) {
    const floor = floorBelow(terrain, x, level);
    const wet = waterAt(terrain, x) && floor === groundAt(terrain, x);
    const inSight = x > left + HANGER.edgeMargin && x < right - HANGER.edgeMargin;
    const roof = inSight && !wet ? roofOver(terrain, x, floor) : null;

    if (roof !== null) {
      return { x, floor, roof };
    }
  }

  return null;
}

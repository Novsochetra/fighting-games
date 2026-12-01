import { BOAT } from '../../data/boats.js';

export const isConvoy = (boat) => !boat.raiders;

// feet on the deck; the ultimate places the hero itself
export function ridesBoat(boat, fighter) {
  return (
    !fighter.airborne &&
    !fighter.removed &&
    fighter.state !== 'ult' &&
    fighter.y === boat.y &&
    fighter.x >= boat.x &&
    fighter.x <= boat.x + boat.width
  );
}

const onDeck = (boat, thing) =>
  thing.y === boat.y && thing.x >= boat.x && thing.x <= boat.x + boat.width;

// whoever stands on a deck goes where it goes, frozen in a hit or not, so nobody slides off it, and
// so does the loot lying on it; `aboard` picks out the only fighters it takes along
export function sail(game, boat, distance, aboard = () => true) {
  for (const fighter of game.fighters) {
    if (ridesBoat(boat, fighter) && aboard(fighter)) {
      fighter.x += distance;
    }
  }

  for (const piece of game.loot ?? []) {
    if (onDeck(boat, piece)) {
      piece.x += distance;
    }
  }

  boat.x += distance;
}

export function paceOf(game, boat) {
  const swell = Math.sin(game.tickCount * BOAT.surgeRate + boat.phase * 2.1);

  return BOAT.speed * (1 + BOAT.surge * swell);
}

const middleOf = (boat) => boat.x + boat.width / 2;

export function nearestConvoyBoat(game, x) {
  let best = null;
  for (const boat of game.boats.filter(isConvoy)) {
    if (!best || Math.abs(middleOf(boat) - x) < Math.abs(middleOf(best) - x)) {
      best = boat;
    }
  }

  return best;
}

import { BOAT, BOAT_KINDS } from '../../data/boats.js';
import { decksOf } from './boat-roofs.js';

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

export const standsAboard = (boat, fighter) =>
  decksOf(boat).some((deck) => ridesBoat(deck, fighter));

// over a boat that carries the air with it (`carriesAir`) a body in a jump goes along, as it would
// off a deck moving under it, so a jump up onto its roof comes down on it
function inItsAir(boat, fighter) {
  return (
    Boolean(BOAT_KINDS[boat.kind]?.carriesAir) &&
    fighter.airborne &&
    !fighter.removed &&
    fighter.state !== 'ult' &&
    fighter.y <= boat.y &&
    fighter.x >= boat.x &&
    fighter.x <= boat.x + boat.width
  );
}

export const carries = (boat, fighter) => standsAboard(boat, fighter) || inItsAir(boat, fighter);

// whoever stands on a deck goes where it goes, frozen in a hit or not, so nobody slides off it, and
// so does the loot lying on it; `aboard` picks out the only fighters it takes along
export function sail(game, boat, distance, aboard = () => true) {
  for (const fighter of game.fighters) {
    if (carries(boat, fighter) && aboard(fighter)) {
      fighter.x += distance;
    }
  }

  const decks = decksOf(boat);
  for (const piece of game.loot ?? []) {
    if (decks.some((deck) => onDeck(deck, piece))) {
      piece.x += distance;
    }
  }

  for (const deck of decks) {
    deck.x += distance;
  }
}

// a raft at a gallop goes as its run has it (sim/gallop/run.js)
export function paceOf(game, boat) {
  if (boat.run) {
    return boat.run.step;
  }

  const swell = Math.sin(game.tickCount * BOAT.surgeRate + boat.phase * 2.1);

  const speed = BOAT_KINDS[boat.kind]?.speed ?? BOAT.speed;

  return speed * (1 + BOAT.surge * swell);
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

import { BOAT, BOAT_KINDS } from '../../data/boats.js';
import { heroesOf } from '../coop/heroes.js';
import { decksOf } from './boat-roofs.js';

// a way summed up tick by tick falls this little short of a whole step
export const EPSILON = 1e-9;

export const isConvoy = (boat) => !boat.raiders;

export const hasMoored = (boat) => boat.x >= boat.mooring;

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

// on it or in the air over it
export const isOver = (boat, { x, y }) => y <= boat.y && x >= boat.x && x <= boat.x + boat.width;

const onDeck = (boat, thing) => thing.y === boat.y && isOver(boat, thing);

export const standsAboard = (boat, fighter) =>
  decksOf(boat).some((deck) => ridesBoat(deck, fighter));

// over a boat that carries the air with it (`carriesAir`) a body in a jump goes along, as it would
// off a deck moving under it, so a jump up onto its roof comes down on it
const inItsAir = (boat, fighter) =>
  Boolean(BOAT_KINDS[boat.kind]?.carriesAir) &&
  fighter.airborne &&
  !fighter.removed &&
  fighter.state !== 'ult' &&
  isOver(boat, fighter);

export const carries = (boat, fighter) => standsAboard(boat, fighter) || inItsAir(boat, fighter);

// the loot that bursts out over one that `carriesLoot` comes down on it
const lootInItsAir = (boat, piece) =>
  Boolean(BOAT_KINDS[boat.kind]?.carriesLoot) && !piece.landed && isOver(boat, piece);

// what the raiders stowed on it (a zone's `breakables`)
const stowedOn = (game, boat) =>
  (game.breakables ?? []).filter((thing) => thing.aboard && onDeck(boat, thing));

// whoever stands on a deck goes where it goes, frozen in a hit or not, so nobody slides off it, and
// so does the loot lying on it; `aboard` picks out the only fighters it takes along
export function sail(game, boat, distance, aboard = () => true) {
  const decks = decksOf(boat);
  const lies = (piece) => decks.some((deck) => onDeck(deck, piece)) || lootInItsAir(boat, piece);
  const riders = game.fighters.filter((fighter) => carries(boat, fighter) && aboard(fighter));
  const loot = (game.loot ?? []).filter(lies);

  for (const moved of [...riders, ...loot, ...decks, ...stowedOn(game, boat)]) {
    moved.x += distance;
  }

  boat.way = (boat.way ?? 0) + distance;
}

// a `steady` boat waits until its way comes to a whole world pixel, the step the screen scrolls by, so
// its deck, everybody on it and the screen that goes along with them (`deckWay`) step together
export function wayNow(boat, distance) {
  if (!BOAT_KINDS[boat.kind]?.steady) {
    return distance;
  }

  const due = (boat.due ?? 0) + distance;
  boat.step = Math.trunc(due + EPSILON);
  boat.due = due - boat.step;

  return boat.step;
}

// the deck itself and the carts that lie alongside it
const sailWith = ({ boats }, deck) =>
  boats.filter((boat) => boat === deck || (boat.target === deck && boat.state === 'docked'));

// how far the steady deck that carries every hero went this tick
export function deckWay(game) {
  const deck = game.boats?.find((boat) => boat.step && boat.moving);
  if (!deck) {
    return 0;
  }

  const decks = sailWith(game, deck);
  const heroes = heroesOf(game).filter(({ away }) => !away);

  return heroes.every((hero) => decks.some((one) => isOver(one, hero))) ? deck.step : 0;
}

// a cart beside the deck goes through the same pool
function isWading({ wallow, target }, x) {
  const pool = wallow ?? target?.wallow;

  return Boolean(pool) && x >= pool.from && x < pool.to;
}

// whether there is water at that spot of a boat's way: its pool, or one it only treads in at its landing
export function isWet(boat, x) {
  const puddles = boat.puddles ?? boat.target?.puddles ?? [];

  return isWading(boat, x) || puddles.some(({ from, to }) => x >= from && x < to);
}

const middleOf = (boat) => boat.x + boat.width / 2;

export const wades = (boat) => isWading(boat, middleOf(boat));

// a raft at a gallop goes as its run has it (sim/gallop/run.js)
export function paceOf(game, boat) {
  if (boat.run) {
    return boat.run.step;
  }

  const swell = Math.sin(game.tickCount * BOAT.surgeRate + boat.phase * 2.1);
  const { speed = BOAT.speed, surge = BOAT.surge } = BOAT_KINDS[boat.kind] ?? {};

  return (wades(boat) ? boat.wallow.speed : (boat.speed ?? speed)) * (1 + surge * swell);
}

export function nearestConvoyBoat(game, x) {
  let best = null;
  for (const boat of game.boats.filter((one) => isConvoy(one) && !one.absent)) {
    if (!best || Math.abs(middleOf(boat) - x) < Math.abs(middleOf(best) - x)) {
      best = boat;
    }
  }

  return best;
}

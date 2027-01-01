import { BOAT, BOAT_KINDS } from '../../../data/boats.js';
import { drownedSpan } from '../../hazards/flood-shore.js';
import { STEP_UP, floorBelow, platformUnder, waterAt } from '../../stage/terrain.js';
import { keepsToCart } from '../../hazards/cart-crew.js';
import { LEAP_REACH, hopTimes, leap } from './hop.js';
import { isLandingTaken } from './landing-spot.js';
import { vaultAcross } from './vault.js';

// a raider leaps from no further back from the water than this, and comes down this far past it
const LEAP_LOOKAHEAD = 12;
const LAND_IN = 10;
// the widest stretch of open water between two decks a raider leaps
const DECK_LEAP = 64;
// how far a boat sails on, to the right, while a raider is in the air
const SAILS_ON = BOAT.speed * hopTimes(0).land;

const hasFloor = (terrain, x, y) => floorBelow(terrain, x, y) - y <= STEP_UP;

// one deck of a slow convoy, a raft that a fight slows (`laden`), the canoe beside it (`alone`) or any other
// kind that is `slow`: a raider who leaps for it has to catch it up
const slowDeck = (terrain, x, y) => {
  const deck = platformUnder(terrain, x, floorBelow(terrain, x, y));
  const { laden, alone, slow } = BOAT_KINDS[deck?.kind] ?? {};

  return laden || alone || slow ? deck : null;
};

// a canoe on its way in or out is gone again before he comes down
const isPassing = (deck) => Boolean(deck?.raiders) && deck.state !== 'docked';

// his leap is thrown to where the deck will be, and waits until that is near enough
function catchUp(x, landing) {
  const spot = landing > x ? landing + SAILS_ON : landing;

  return Math.abs(spot - x) <= LEAP_REACH ? spot : null;
}

// on a lake it leaps from deck to deck: to the next one within reach, or not at all
function nextDeck(terrain, { x, y }, side) {
  for (let step = LEAP_LOOKAHEAD; step <= LEAP_LOOKAHEAD + DECK_LEAP; step++) {
    const deckX = x + side * step;
    const slow = slowDeck(terrain, deckX, y);
    if (hasFloor(terrain, deckX, y) && !isPassing(slow)) {
      const landing = deckX + side * LAND_IN;

      return slow ? catchUp(x, landing) : landing;
    }
  }

  return null;
}

// flooded ground too wide for one leap he crosses by its decks; with none on his way he leaps short
const overFlood = (terrain, raider, { side, landing }) =>
  Math.abs(landing - raider.x) <= LEAP_REACH
    ? landing
    : (nextDeck(terrain, raider, side) ?? landing);

const isWalkingOn = ({ state, walkDirection }) => state === 'walk' && walkDirection > 0;

// only a raider walking toward `targetX` with a moat in the way leaps it; one backing off stops at
// the edge. Returns the spot on the far bank it leaps to, or null
export function planLeap(terrain, raider, targetX) {
  if (!isWalkingOn(raider)) {
    return null;
  }

  const side = raider.facing;
  const ahead = raider.x + side * LEAP_LOOKAHEAD;
  const moat = waterAt(terrain, ahead);
  const water = moat ?? drownedSpan(terrain, ahead);

  if (!water || hasFloor(terrain, ahead, raider.y)) {
    return null;
  }

  if (water.lake) {
    return keepsToCart(terrain, raider) ? null : nextDeck(terrain, raider, side);
  }

  const [nearEdge, farEdge] = side > 0 ? [water.from, water.to] : [water.to, water.from];

  if (side * (targetX - nearEdge) <= 0) {
    return null;
  }

  const landing = farEdge + side * LAND_IN;

  return moat ? landing : overFlood(terrain, raider, { side, landing });
}

export function tryLeap(game, raider, targetX) {
  if (raider.def.vaults) {
    return vaultAcross(game, raider, targetX);
  }

  const toX = planLeap(game.terrain, raider, targetX);

  if (toX === null || isLandingTaken(game, raider, toX)) {
    return false;
  }

  leap(game, raider, toX);

  return true;
}

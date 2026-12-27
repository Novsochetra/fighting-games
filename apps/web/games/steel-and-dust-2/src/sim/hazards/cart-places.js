import { BOAT_KINDS } from '../../data/boats.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { alongside, lakeUnder } from './raider-boat-berths.js';
import { isLeftBehind, wrecksInSight } from './empty-carts.js';

// it comes into sight whole: a cart behind has its team ahead of it
const OUT = 4;
// clear of a wreck, and of the team before it
const APART = 12;
const SHORT_OF_LANDING = 150;

export const isCart = ({ kind }) => Boolean(BOAT_KINDS[kind].cart);

export const keepsBerth = (cart) => !isCart(cart) || !isLeftBehind(cart);

const leadsOf = ({ kind }) => BOAT_KINDS[kind].leads;

// one ahead halts well short of the landing, or it would go over where the heroes get off
const haltOf = ({ target }) => target.mooring - SHORT_OF_LANDING;

export const berthOf = (cart) =>
  cart.side < 0 ? alongside(cart) : Math.min(alongside(cart), haltOf(cart));

// at its last place, or past its berth and waiting for the deck to come on
export const hasHalted = (cart) =>
  (cart.side > 0 && cart.x >= haltOf(cart)) || cart.x > berthOf(cart) + 1;

// one may have closed up into the place of another that was leaving: called back, both would lie on it
export function placeRow(game, { target, side }) {
  game.boats
    .filter((boat) => boat.target === target && boat.side === side && keepsBerth(boat))
    .sort((first, second) => second.x - first.x)
    .forEach((boat, place) => Object.assign(boat, { berth: place }));
}

// the far end of the carts that already stand ahead of the deck: the next one waits clear of the last team
const queueAhead = (game, { target }) =>
  game.boats
    .filter((boat) => boat.raiders && boat.side > 0 && boat.target === target && keepsBerth(boat))
    .map((boat) => boat.x + boat.width + leadsOf(boat) + APART);

// those of the row between a cart from behind and the deck, on their way in or alongside
const rowBefore = (game, { target, berth }) =>
  game.boats.filter(
    (boat) =>
      boat.raiders &&
      boat.side < 0 &&
      boat.target === target &&
      keepsBerth(boat) &&
      boat.berth < berth,
  );

// a hero who has gone over onto a cart draws the screen back with him, so a new one starts behind whatever
// is there, and not only behind the screen's edge
function startBehind(game, cart) {
  const whole = cart.width + leadsOf(cart);
  const taken = [...wrecksInSight(game, cart), ...rowBefore(game, cart)];

  return Math.min(
    screenEdges(game).left - whole - OUT,
    alongside(cart),
    ...taken.map(({ x }) => x - whole - APART),
  );
}

export const cartStart = (game, cart) =>
  cart.side < 0
    ? startBehind(game, cart)
    : Math.max(screenEdges(game).right + OUT, ...queueAhead(game, cart));

// a cart from behind is first seen at the screen's edge, one from ahead stands there with its team
// beyond it: that much has to be on the bed
export function cartHasRoom(game, cart) {
  const { left } = screenEdges(game);
  if (cart.side < 0) {
    return Boolean(lakeUnder(game, left)) && Boolean(lakeUnder(game, alongside(cart)));
  }

  const start = cartStart(game, cart);

  return Boolean(lakeUnder(game, start)) && start <= haltOf(cart);
}

import { BOAT, BOAT_KINDS } from '../../data/boats.js';
import { clamp } from '../../lib/math.js';
import { LEAP_REACH } from '../brains/enemy/hop.js';
import { hasMoored, ridesBoat, sail } from './boat-motion.js';
import { keepOnCart, rideInPlace } from './cart-crew.js';
import { berthOf, cartStart, hasHalted, isCart, keepsBerth, placeRow } from './cart-places.js';
import {
  bolt,
  canBolt,
  dropBack,
  isOutOfSight,
  lieBehind,
  takeAway,
  wrecksInSight,
} from './empty-carts.js';
import { alongside } from './raider-boat-berths.js';

const BACKS_UP = 0.5;
// an empty one keeps its place for so long, so that one more behind it can use its stage as a bridge
const EMPTY_WAIT = { behind: 110, ahead: 12 };

const waitOf = (game, cart) =>
  cart.side > 0 || isOutOfSight(game, cart) ? EMPTY_WAIT.ahead : EMPTY_WAIT.behind;

// an empty one that has only begun to fall behind trots up again before one more, or that would run through
// it; true when one does
export function callBack(game, { kind, target, side }) {
  const leaving = game.boats.filter(
    (cart) => cart.state === 'leaving' && cart.target === target && cart.side === side,
  );
  if (!isCart({ kind }) || side > 0 || leaving.length === 0) {
    return false;
  }

  leaving.forEach((cart) => Object.assign(cart, { state: 'docked', wait: 0 }));
  placeRow(game, { target, side });

  return true;
}

function fallInBehind(cart) {
  if (cart.side > 0 && alongside({ ...cart, side: -1, berth: 0 }) >= cart.x) {
    Object.assign(cart, { side: -1, berth: Infinity });
  }
}

function go(game, cart, distance) {
  cart.moving = distance !== 0;
  sail(game, cart, distance);
}

// heard once, as it sets off to come alongside
function rattle(game, cart) {
  if (cart.moving && !cart.heard) {
    cart.heard = true;
    game.io.sfx('oxCart', false, { x: cart.x });
  }
}

// one who has not waited for it to come alongside, and has leapt across, fights on the deck
function letOff({ raiders, target }) {
  for (const raider of raiders.filter((one) => ridesBoat(target, one))) {
    raider.aboard = null;
  }
}

function dock(cart) {
  cart.state = 'docked';
  cart.raiders.forEach((raider) => {
    raider.aboard = null;
  });
}

// oxen never go backward, or their feet would slide: a cart from behind trots up and slows, and one
// from ahead stands on the bed until the deck has come up to it. Were the deck to stop short of it,
// they would have to back
function wayUp(game, cart) {
  const race = BOAT_KINDS[cart.kind].speed;
  if (wrecksInSight(game, cart).length > 0) {
    return clamp(cartStart(game, cart) - cart.x, 0, race);
  }

  const gap = berthOf(cart) - cart.x;
  const stoppedShort = gap < 0 && hasMoored(cart.target);
  const slowing = Math.max(BOAT.speed * 2, (gap * race) / BOAT.dockSlow);

  return clamp(gap, stoppedShort ? -BACKS_UP : 0, Math.min(race, slowing));
}

function comeUp(game, cart) {
  go(game, cart, wayUp(game, cart));
  rideInPlace(game, cart);
  letOff(cart);
  rattle(game, cart);
  if (Math.abs(berthOf(cart) - cart.x) < 0.5) {
    dock(cart);
  }
}

const isBeside = (cart) => (one) =>
  one !== cart && one.target === cart.target && one.side === cart.side && keepsBerth(one);

// it comes up into the place a cart between it and the deck has left, or its men would stand over the open
// bed with no way across
function closeUp(game, cart) {
  const between = game.boats.filter(isBeside(cart)).filter(({ berth }) => berth < cart.berth);
  cart.berth = Math.min(cart.berth, between.length);
}

// how far it may go this tick to its place by the deck
function wayToBerth(cart) {
  const gap = berthOf(cart) - cart.x;

  return clamp(gap, hasMoored(cart.target) ? -BACKS_UP : 0, BOAT_KINDS[cart.kind].speed);
}

const hasCrew = (game, cart) => game.fighters.some((fighter) => ridesBoat(cart, fighter));

// he would come down on the bed where it has been
const isLeaptFor = (game, { x, width }) =>
  game.fighters.some(
    (one) =>
      one.side === 'enemy' && one.state === 'air' && one.x > x - LEAP_REACH && one.x < x + width,
  );

// the men of one further out come over its stage
function isNeeded(game, cart) {
  const isManned = (one) => one.state === 'racing' || hasCrew(game, one);

  return (
    hasCrew(game, cart) ||
    isLeaptFor(game, cart) ||
    game.boats
      .filter(isBeside(cart))
      .some((one) => one.raiders && one.berth > cart.berth && isManned(one))
  );
}

// out of sight it is gone at once: its place in the row is for the next one
function leave(game, cart) {
  if (isOutOfSight(game, cart)) {
    takeAway(game, cart);
    return;
  }

  const pace = cart.moving ? BOAT.speed : 0;
  const state = canBolt(game, cart) ? 'bolting' : 'leaving';
  Object.assign(cart, { state, pace });
}

function keepUp(game, cart) {
  fallInBehind(cart);
  closeUp(game, cart);
  sail(game, cart, wayToBerth(cart));
  cart.moving = cart.target.moving && !hasHalted(cart);
  keepOnCart(game, cart);

  cart.wait = isNeeded(game, cart) ? 0 : cart.wait + 1;
  if (cart.wait > waitOf(game, cart)) {
    leave(game, cart);
  }
}

// men who have come back onto it are not left behind on it, out of everybody's reach
function fallBehind(game, cart) {
  if (cart.side < 0 && hasCrew(game, cart)) {
    Object.assign(cart, { state: 'docked', wait: 0 });
    return;
  }

  dropBack(game, cart);
}

// what a cart drawn by oxen does in place of an engine boat (raider-boats.js)
export const CART_STATES = {
  racing: comeUp,
  docked: keepUp,
  leaving: fallBehind,
  bolting: bolt,
  tipped: lieBehind,
};

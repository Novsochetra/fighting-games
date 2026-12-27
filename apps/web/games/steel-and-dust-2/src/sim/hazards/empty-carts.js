import { BOAT, BOAT_KINDS, wrecksOf } from '../../data/boats.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { sail } from './boat-motion.js';
import { joltLootAcross } from './cart-crew.js';
import { lakeUnder } from './raider-boat-berths.js';

// what a cart is once the deck has gone on without it: its place alongside is free again
const LEFT_BEHIND = new Set(['leaving', 'bolting', 'tipped']);

export const isLeftBehind = ({ state }) => LEFT_BEHIND.has(state);

const SLOWS = 0.05;
// left behind, it goes over once the deck is this far from it; one ahead of the deck at once
const TIPS_AT = 44;
// a wreck lies no nearer than this to the last one
const WRECKS_APART = 100;
// the bed this far back from where the deck moors stays on the screen for good, and a cart that comes up would wait
// for ever for a wreck there to be out of sight
const SEEN_BEHIND = 200;
const LONG_RUN = 460;

const leadsOf = ({ kind }) => BOAT_KINDS[kind].leads;

function nearestWreck(game, cart) {
  const ways = game.boats
    .filter(({ state }) => state === 'tipped')
    .map(({ x }) => Math.abs(x - cart.x));

  return Math.min(...ways, Infinity);
}

// with the bank or a pool in the way of its run ahead, the ox set free runs back the way it came
function hasToTurn(game, { x, target }) {
  const end = x + LONG_RUN;
  const { wallow } = target;

  return (
    end > lakeUnder(game, target.x).to || Boolean(wallow && x < wallow.to && end > wallow.from)
  );
}

function raiseDust(game, cart) {
  const { feet } = BOAT_KINDS[cart.kind].gait;
  for (let x = cart.x; x <= cart.x + cart.width; x += 8) {
    addDust(game, { x, y: cart.y + feet, count: 4 });
  }
}

function tipOver(game, cart) {
  const { platforms } = game.terrain;
  platforms.splice(platforms.indexOf(cart), 1);

  const poses = wrecksOf(cart.kind);
  const turn = (cart.target.wrecks ?? 0) % poses.length;
  cart.target.wrecks = turn + 1;
  cart.wreck = poses[turn];

  Object.assign(cart, { state: 'tipped', moving: false, tippedAt: game.tickCount });
  cart.fleesBack = hasToTurn(game, cart);

  raiseDust(game, cart);

  // the elephant gives it a push in passing
  if (cart.side > 0) {
    Object.assign(cart.target, { calledAt: game.tickCount, sprays: false });
  }

  shake(game, 2, 10);
  game.io.sfx('timber', false, { x: cart.x });
}

function goOn(game, cart, pace) {
  cart.pace = pace;
  cart.moving = pace > 0;
  sail(game, cart, pace);
  joltLootAcross(game, cart);
}

const isPastLeftEdge = (game, cart, by) =>
  cart.x + cart.width + leadsOf(cart) < screenEdges(game).left - by;

export const isOutOfSight = (game, cart) => isPastLeftEdge(game, cart, 0);

export function takeAway({ terrain }, cart) {
  cart.gone = true;
  terrain.platforms = terrain.platforms.filter((platform) => platform !== cart);
}

function isClearBehind({ kind, x, width, target }) {
  const end = x + width;

  return (
    target.x - end > TIPS_AT + BOAT_KINDS[kind].apart.behind && end < target.mooring - SEEN_BEHIND
  );
}

// with nobody left on it the team slows and stops, and the deck goes on without it
export function dropBack(game, cart) {
  goOn(game, cart, Math.max(0, cart.pace - SLOWS));
  if (isPastLeftEdge(game, cart, BOAT.offScreen)) {
    takeAway(game, cart);
    return;
  }

  const isClear = cart.side > 0 || isClearBehind(cart);
  if (isClear && cart.pace === 0 && nearestWreck(game, cart) > WRECKS_APART) {
    tipOver(game, cart);
  }
}

// before it is out of sight it runs this far, and there has to be bed for all of that
const BOLTS = 230;
export const canBolt = (game, { side, x }) => side > 0 && lakeUnder(game, x)?.to > x + BOLTS;

// one that stood ahead of the deck, with nobody left to hold the team, is off before it is run down
export function bolt(game, cart) {
  goOn(game, cart, Math.min(BOAT_KINDS[cart.kind].speed, cart.pace + SLOWS));
  if (cart.x > screenEdges(game).right + BOAT.offScreen) {
    takeAway(game, cart);
  }
}

export function lieBehind(game, cart) {
  cart.gone = isPastLeftEdge(game, cart, BOAT.offScreen);
}

const isInSight = (game, { x, width }) => x + width > screenEdges(game).left;

// a cart that comes up from behind keeps out of sight as long as there are any, or it would run through them
export const wrecksInSight = (game, { side, target }) =>
  side > 0
    ? []
    : game.boats.filter(
        (boat) => boat.target === target && boat.state === 'tipped' && isInSight(game, boat),
      );

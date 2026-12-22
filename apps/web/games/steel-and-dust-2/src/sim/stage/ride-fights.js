import { createFighter } from '../fighters/create-fighter.js';
import { allHeroesDown, heroNear } from '../coop/heroes.js';
import { shake } from '../fx/camera-fx.js';
import { floodSplash } from '../fx/flood-fx.js';
import { addDust } from '../fx/particles.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { rideProgress } from './ride-motion.js';

// how far past the deck's end a raider sets off, and how far under the deck: up out of the water
// that climbs the shaft, or off a ledge level with it
const SETS_OFF = { water: { out: 14, under: 46, arc: 34 }, ledge: { out: 44, under: 0, arc: 16 } };
// the row the water lies at under a deck it climbs with
const WATER_UNDER = 24;
const HOP_TICKS = 24;
const HOP_EVERY = 26;
const LANDS_INSIDE = 18;
const SIDES = { left: -1, right: 1 };

// a ride that fights (`fights`: [{ at, kinds, from, first }]) stops at these shares of the way for
// raiders to come aboard, the first over the `first` end of its deck and the others by turns
export function rideFights(exit) {
  return exit.fights && { fights: exit.fights.map((fight) => ({ ...fight })), boarders: [] };
}

export const isFightingRide = (game) => Boolean(game.stage.exit?.fights);

// the deck is the whole field: no one is knocked or walks off it into the shaft
export function deckArena(exit) {
  const left = exit.x + exit.shift;

  return exit.fights ? { left, right: left + exit.width } : null;
}

function boarderOf(game, ride, { kind, side, from, wait }) {
  const { x, width } = ride.carrier;
  const { out, under, arc } = SETS_OFF[from];
  const end = side < 0 ? x : x + width;
  const start = { x: end + side * out, y: ride.to.floor + under };

  const raider = createFighter('enemy', kind, start.x, start.y);
  Object.assign(raider, { facing: -side, state: 'air', airborne: true, onRide: true });
  refreshPose(raider);

  return { raider, start, endX: end - side * LANDS_INSIDE, arc, from, wait, time: 0 };
}

function callAboard(game, ride, { kinds, from = 'ledge', first = 'left' }) {
  ride.boarders = kinds.map((kind, i) => {
    const side = i % 2 ? -SIDES[first] : SIDES[first];

    return boarderOf(game, ride, { kind, side, from, wait: i * HOP_EVERY });
  });

  shake(game, 3, 14);
  game.io.sfx('heavy');
}

function setDown(game, ride, { raider }) {
  const { x } = raider;
  Object.assign(raider, { y: ride.to.floor, vy: 0, airborne: false, state: 'idle', stateTime: 0 });
  raider.facing = heroNear(game, x).x >= x ? 1 : -1;
  refreshPose(raider);

  game.fighters.push(raider);
  addDust(game, { x, y: ride.to.floor, count: 4 });
  game.io.sfx('land', false, { x });
}

function setOff(game, ride, { raider, from }) {
  const { x } = raider;
  if (from === 'water') {
    floodSplash(game, { x, y: ride.to.floor + WATER_UNDER });
  } else {
    game.io.sfx('jump', false, { x });
  }
}

function hop(game, ride, boarder) {
  if (boarder.time === 0) {
    setOff(game, ride, boarder);
  }

  const { raider, start, endX, arc } = boarder;
  boarder.time++;
  const share = boarder.time / HOP_TICKS;
  const y = start.y + (ride.to.floor - start.y) * share - arc * 4 * share * (1 - share);
  raider.vy = y - raider.y;
  Object.assign(raider, { x: start.x + (endX - start.x) * share, y });
  raider.animTime++;
  refreshPose(raider);

  if (boarder.time >= HOP_TICKS) {
    setDown(game, ride, boarder);
  }
}

function stepBoarders(game, ride) {
  for (const boarder of ride.boarders) {
    if (boarder.wait > 0) {
      boarder.wait--;
    } else {
      hop(game, ride, boarder);
    }
  }

  ride.boarders = ride.boarders.filter(({ time }) => time < HOP_TICKS);
}

const standsAboard = (fighter) => fighter.onRide && fighter.state !== 'ko';

// whether the lift is stuck where it is: while raiders come aboard or stand on its deck, or no hero
// is left on his feet to ride it
export function holdForRaiders(game, ride) {
  if (!ride.fights) {
    return false;
  }

  if (ride.fights.length && rideProgress(ride) >= ride.fights[0].at) {
    callAboard(game, ride, ride.fights.shift());
  }

  stepBoarders(game, ride);
  const held = ride.boarders.length > 0 || game.fighters.some(standsAboard) || allHeroesDown(game);

  if (ride.held && !held) {
    shake(game, 1, 10);
    game.io.sfx('creak');
  }

  ride.held = held;

  return held;
}

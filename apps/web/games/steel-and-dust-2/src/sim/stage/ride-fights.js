import { createFighter } from '../fighters/create-fighter.js';
import { allHeroesDown, heroNear } from '../coop/heroes.js';
import { shake } from '../fx/camera-fx.js';
import { floodSplash } from '../fx/flood-fx.js';
import { addDust } from '../fx/particles.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { joinCrew } from './crew.js';
import { freeWinch, stepJam } from './ride-jam.js';
import { fly, getReady, isOnRope, leadOf, touchDown } from './ride-leap.js';
import { rideProgress } from './ride-motion.js';
import { strikeDeck } from './ride-swing.js';

// how far past the deck's end a raider sets off, and how far under the deck: up out of the water
// that climbs the shaft, off a ledge level with it, or off the hoist's rope over the deck's middle
const SETS_OFF = {
  water: { out: 14, under: 46, arc: 34 },
  ledge: { out: 44, under: 0, arc: 16 },
  above: { out: -36, under: -84, arc: 12 },
};
// the row the water lies at under a deck it climbs with
const WATER_UNDER = 24;
const HOP_TICKS = 24;
const HOP_EVERY = 26;
// a raider on the hoist's rope jerks the deck under it this often
const TUGS = 9;
// how far inside the end he comes over
const LANDS = { left: 18, right: 18 };
const SIDES = { left: -1, right: 1 };

// a ride that fights (`fights`: [{ at, kinds, from, first }]) stops at these shares of the way for
// raiders to come aboard, the first over the `first` end of its deck and the others by turns
export function rideFights(exit) {
  return exit.fights && { fights: exit.fights.map(fightOf), boarders: [] };
}

// raiders who are `seen` waiting along the way are there from the start
function fightOf(fight) {
  const raiders = fight.seen && fight.kinds.map((kind) => createFighter('enemy', kind, 0, 0));

  return { ...fight, ...(raiders && { raiders }) };
}

export const isFightingRide = (game) => Boolean(game.stage.exit?.fights);

// the deck is the whole field: no one is knocked or walks off it into the shaft
export function deckArena(exit) {
  const left = exit.x + exit.shift;

  return exit.fights ? { left, right: left + exit.width } : null;
}

function boarderOf(ride, { raider, side, fight, wait }) {
  const { x, width } = ride.carrier;
  const { from = 'ledge' } = fight;
  const { out, under, arc } = SETS_OFF[from];
  const end = side < 0 ? x : x + width;
  const start = { x: end + side * out, y: ride.to.floor + under };

  Object.assign(raider, { ...start, facing: -side, state: 'air', airborne: true, onRide: true });
  refreshPose(raider);

  const { leaps = false, lands = LANDS } = fight;
  const endX = end - side * lands[side < 0 ? 'left' : 'right'];

  return { raider, side, start, endX, arc, from, leaps, wait, time: 0 };
}

export const sideOfBoarder = ({ first = 'left' }, i) => (i % 2 ? -SIDES[first] : SIDES[first]);

function callAboard(game, ride, fight) {
  const { kinds, raiders, leaps, from } = fight;
  const lead = leaps ? leadOf(from) : 0;
  ride.boarders = kinds.map((kind, i) => {
    const raider = raiders?.[i] ?? createFighter('enemy', kind, 0, 0);
    joinCrew(game, raider);
    const side = sideOfBoarder(fight, i);

    return boarderOf(ride, { raider, side, fight, wait: lead + i * HOP_EVERY });
  });

  shake(game, 3, 14);
  game.io.sfx('heavy');
}

function setDown(game, ride, { raider, leaps }) {
  const { x } = raider;
  Object.assign(raider, { y: ride.to.floor, vy: 0, airborne: false, state: 'idle', stateTime: 0 });
  raider.facing = heroNear(game, x).x >= x ? 1 : -1;
  refreshPose(raider);

  game.fighters.push(raider);
  addDust(game, { x, y: ride.to.floor, count: 4 });
  game.io.sfx('land', false, { x });
  strikeDeck(game, ride, { x, by: 3 });
  if (leaps) {
    touchDown(raider);
  }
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
  if (boarder.leaps) {
    fly(raider, share);
  }

  if (boarder.time >= HOP_TICKS) {
    setDown(game, ride, boarder);
  }
}

// one who leaps shouts as he gathers himself at the sill, or takes hold of the rope
function awaitTurn(game, ride, boarder) {
  const { raider, leaps, from, wait } = boarder;
  if (leaps) {
    getReady(boarder);
  }

  if (leaps && wait === leadOf(from)) {
    game.io.sfx('voiceHurt', false, { x: raider.x, rate: raider.def.voicePitch || 1 });
  }

  if (isOnRope(boarder) && wait % TUGS === 0) {
    strikeDeck(game, ride, { x: raider.x, by: 1 });
  }

  boarder.wait--;
}

function stepBoarders(game, ride) {
  for (const boarder of ride.boarders) {
    if (boarder.wait > 0) {
      awaitTurn(game, ride, boarder);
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
    freeWinch(ride);
  }

  ride.held = held;

  return held && !stepJam(game, ride);
}

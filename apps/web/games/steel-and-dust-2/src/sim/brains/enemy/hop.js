import { jump } from '../../fighters/actions.js';
import { GRAVITY } from '../../fighters/physics.js';
import { dropThrough, nudge } from '../../fighters/terrain-motion.js';
import { drownedBetween } from '../../hazards/flood-shore.js';
import { claimLeap } from '../../stage/crew.js';
import { missionOf } from '../../stage/mission.js';
import { STEP_UP, groundAt, waterAt } from '../../stage/terrain.js';
import { standStill } from './movement.js';

const HOP_VY = -5.8;
const HOP_SPEED = 1.4;
// a leap over a moat is the same hop thrown further, to clear the water from its very edge
const LEAP_SPEED = 2.2;
// the hop peaks 53px up; anything taller than this is left alone so a raider never hops at a
// ledge it cannot land on
export const HOP_REACH = 48;
// a leap up onto a roof higher than that peaks this far over it
const OVER_ROOF = 5;
// thinking ticks between two changes of level, so a raider never hops back and forth
export const HOP_WAIT = 50;

const liftFor = (rise) =>
  rise > HOP_REACH ? Math.sqrt(2 * GRAVITY * (rise + OVER_ROOF)) : -HOP_VY;

// the tick a hop has risen far enough to pass over a face `rise` tall (its top within a step),
// and the tick it comes back down to that height
export function hopTimes(rise) {
  let height = 0;
  let lift = liftFor(rise);
  let ticks = 0;
  let clear = 0;
  while (lift > 0 || height > rise) {
    lift -= GRAVITY;
    height += lift;
    ticks++;
    if (!clear && height >= rise - STEP_UP) {
      clear = ticks;
    }
  }

  return { clear, land: ticks };
}

// slow enough to come down on the spot `travel` away and, with a face in the way, to reach it
// only once high enough to pass over it
export function hopSpeed({ travel, faceGap, rise }) {
  const { clear, land } = hopTimes(rise);
  const overFace = faceGap === null ? Infinity : faceGap / (clear + 1);

  return Math.sign(travel) * Math.min(HOP_SPEED, Math.abs(travel) / land, overFace);
}

// the furthest a leap goes and still comes down at the height it left from
export const LEAP_REACH = LEAP_SPEED * hopTimes(0).land;

export function isResting(raider) {
  return raider.ai.hopWait > 0;
}

export function lipAhead(terrain, raider, side, reach) {
  for (let step = 1; step <= reach; step++) {
    if (groundAt(terrain, raider.x + side * step) - raider.y > STEP_UP) {
      return raider.x + side * step;
    }
  }

  return null;
}

export const isWet = (terrain, x) =>
  waterAt(terrain, x) !== null || drownedBetween(terrain, x - STEP_UP, x + STEP_UP);

function holdOnGround(game, raider) {
  if (claimLeap(game, raider.def)) {
    return false;
  }

  standStill(raider);

  return true;
}

// a hair short of a face, by rounding, a hop carries him no way at all, and he would spring up and down
// there for good: after a few in vain he takes the next from a step back, on a road whose raiders find a
// way (`raidersFindAWay` on its mission)
const IN_VAIN = 3;
const STEP_BACK = 1;

function standOff(game, raider, faceX) {
  if (!missionOf(game).raidersFindAWay) {
    return;
  }

  const { ai } = raider;
  ai.hopsInVain = ai.hopFrom === raider.x ? ai.hopsInVain + 1 : 0;
  if (faceX !== null && ai.hopsInVain >= IN_VAIN) {
    nudge(game.terrain, raider, STEP_BACK * (Math.sign(raider.x - faceX) || -raider.facing));
  }

  ai.hopFrom = raider.x;
}

// `faceX` is where a face in the way begins, or null when the hop rises through a platform
export function hop(game, raider, { toX, faceX, rise }) {
  if (holdOnGround(game, raider)) {
    return;
  }

  standOff(game, raider, faceX);
  const travel = toX - raider.x;
  const faceGap = faceX === null ? null : Math.abs(faceX - raider.x);
  jump(game, raider, { vy: -liftFor(rise), vx: hopSpeed({ travel, faceGap, rise }) });
  raider.ai.hopWait = HOP_WAIT;
}

// a man of stone (`heavyFooted`) throws himself over low and fast, no higher than it takes to come
// down on the far side
const STONE_SPEED = 3.1;
const LOWEST = 2.4;
const lowestLift = (travel) =>
  Math.min(-HOP_VY, Math.max(LOWEST, (travel * GRAVITY) / (2 * STONE_SPEED) + GRAVITY));

const leapOf = ({ heavyFooted }, travel) =>
  heavyFooted
    ? { lift: lowestLift(travel), most: STONE_SPEED }
    : { lift: -HOP_VY, most: LEAP_SPEED };

// a hop that comes down on the spot `toX` away at the height it left from, however far that is
export function leap(game, raider, toX) {
  if (holdOnGround(game, raider)) {
    return;
  }

  const travel = toX - raider.x;
  const { lift, most } = leapOf(raider.def, Math.abs(travel));
  const land = Math.floor((2 * lift) / GRAVITY);

  jump(game, raider, {
    vy: -lift,
    vx: Math.sign(travel) * Math.min(most, Math.abs(travel) / land),
  });

  raider.ai.hopWait = HOP_WAIT;
}

export function drop(game, raider) {
  if (!dropThrough(game, raider)) {
    return false;
  }

  Object.assign(raider.ai, { hopWait: HOP_WAIT, landsAt: null });

  return true;
}

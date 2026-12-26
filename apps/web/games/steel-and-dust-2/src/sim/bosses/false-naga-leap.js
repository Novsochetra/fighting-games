import { shake } from '../fx/camera-fx.js';
import { LEAP, LEAP_DRAWN } from '../../data/enemies/moves/false-naga-leaps.js';
import { findLast } from '../../lib/lists.js';
import { isInOpenPool, leapEndNear, otherLeapEnd, rowAt, waterAtIt } from './false-naga-places.js';
import { DRIPS, endSwim } from './false-naga-swim.js';
import { swellUp } from './false-naga-swell.js';
import {
  boilAt,
  greatSplash,
  gushAt,
  plopAt,
  poolSplash,
  ringAt,
  ringBehind,
} from './false-naga-water.js';

const { leg, pace, ends } = LEAP;
// nothing of it is left over the water
const SUNK_BY_LEAP = 96;
// the hill of water it comes up through falls back from it in so many ticks
const HILL = { high: 0.42, falls: 14 };
const BREAKS_OUT = 3;
// its blades leave the pool it came from last of all, once its head is in the other; that pool boils up round
// its body as it follows
const BLADES_LEAVE = 38;
const FOLLOWS = [35, 41, 47, 53];
const BLADES_IN = ends - 2;
// the leg that still stands in the pool it came from has foam round its foot
const STANDS = [10, 16, 22, 28, 34];
// rings go out where it will come down, from here on
const RINGS = { from: 10, every: 8 };
// what strikes stands so far under its eye
const JAW = 10;

function headAt({ from, to }, time) {
  const round = Math.abs(to - from) / 2;
  const gone = pace * time - leg;
  const turned = gone / round;
  if (turned <= 0) {
    return { share: 0, up: leg + gone };
  }

  return turned < Math.PI
    ? { share: (1 - Math.cos(turned)) / 2, up: leg + round * Math.sin(turned) }
    : { share: 1, up: leg + Math.PI * round - gone };
}

export const headInAt = ({ from, to }) =>
  Math.round((2 * leg + (Math.PI * Math.abs(to - from)) / 2) / pace);

// the bow stands on the lower water of its two pools, so that neither of its feet hangs in the air
const footOf = (game, { from, to }) => Math.max(waterAtIt(game, from), waterAtIt(game, to));

export function leapAt(game, leap, time) {
  const { share, up } = headAt(leap, time);
  const x = leap.from + (leap.to - leap.from) * share;

  return { x, y: Math.min(rowAt(game, x), Math.round(footOf(game, leap) - up + JAW)) };
}

// where the drawing hangs whose turn it is: with both its feet in the mouths of the pools
function drawingAt(game, leap, time) {
  const drawing = findLast(LEAP_DRAWN, ({ at }) => at <= time);
  const next = LEAP_DRAWN[LEAP_DRAWN.indexOf(drawing) + 1]?.at ?? ends;
  const share = (time - drawing.at) / (next - drawing.at);
  const [first, last] = drawing.high;
  const foot = drawing.pool ? waterAtIt(game, leap[drawing.pool]) : footOf(game, leap);

  return {
    x: (leap.from + leap.to) / 2,
    y: Math.round(foot - first - (last - first) * share),
  };
}

function begin(game, boss, pool) {
  const from = leapEndNear(game, boss.x);
  pool.leap = { from, to: otherLeapEnd(game, from) };
  pool.sunk = 0;
  endSwim(game, pool);
  boss.facing = Math.sign(pool.leap.to - from);
  boss.dripping = DRIPS;
}

function ringWhereItLands(game, { to }, time) {
  if (time < RINGS.from || (time - RINGS.from) % RINGS.every !== 0) {
    return;
  }

  ringAt(game, to);
  if (!isInOpenPool(game, to)) {
    ringBehind(game, to);
  }
}

function breakOut(game, { from }) {
  greatSplash(game, from);
  gushAt(game, from);
  shake(game, 2, 12);
}

function goIn(game, { to }) {
  greatSplash(game, to);
  gushAt(game, to);
  shake(game, 4, 16);
}

function breakWater(game, leap, time) {
  const headIn = headInAt(leap);
  if (time < headIn) {
    ringWhereItLands(game, leap, time);
  }

  if (time === BREAKS_OUT) {
    breakOut(game, leap);
  }

  if (time === BLADES_LEAVE) {
    poolSplash(game, leap.from, { vol: 0.5 });
  }

  if (time === headIn) {
    goIn(game, leap);
  }

  if (FOLLOWS.includes(time)) {
    gushAt(game, leap.to);
  }

  if (STANDS.includes(time)) {
    boilAt(game, leap.from);
  }

  if (time === BLADES_IN) {
    plopAt(game, leap.to);
  }
}

export function leapOver(game, boss, _move, time) {
  const { pool } = boss;
  if (time === 0) {
    begin(game, boss, pool);
  }

  const { leap } = pool;
  boss.vx = 0;
  Object.assign(boss, leapAt(game, leap, time));
  leap.seat = drawingAt(game, leap, time);
  if (time < HILL.falls) {
    swellUp(game, boss, { x: leap.from, high: HILL.high * (1 - time / HILL.falls) });
  }

  breakWater(game, leap, time);
  if (time >= ends - 1) {
    pool.leap = null;
    pool.sunk = SUNK_BY_LEAP;
  }
}

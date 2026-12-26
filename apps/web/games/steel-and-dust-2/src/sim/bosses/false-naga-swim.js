import { heroNear } from '../coop/heroes.js';
import { closePlace, leapEndNear, middleOf, nextPlace, rowAt } from './false-naga-places.js';
import { shunsOpenPool } from './false-naga-room.js';
import { circleAt, depthAt, shareOf, swumTo } from './false-naga-timeline.js';
import { boilAt, poolSplash, ringAt } from './false-naga-water.js';

// deeper than this nothing is left of it over the water
export const UNDER = 88;
const RING_EVERY = 22;
const SETTLES = 1.5;
// struck out of a dive it is up again soon
const COMES_UP = 0.1;
const SWIMS_BACK = 0.8;
const HEAVES = 3;
export const DRIPS = 80;

export const hiddenShare = ({ pool }) =>
  pool?.leap ? 1 : Math.min(1, Math.max(0, pool?.sunk ?? 0) / UNDER);

// what the pools know of it: how far down it is, and where the long dark shape of it swims
export function poolOf(boss) {
  boss.pool ??= { sunk: 0, swim: null, stood: 0, still: 0, trip: null };

  return boss.pool;
}

// it turns up out of the lake: what was seen of its long shape there is `swam` from then on
// (render/fighters/false-naga-deep.js)
export function endSwim(game, pool) {
  if (pool.swim) {
    pool.swam = { ...pool.swim, at: game.tickCount };
  }

  pool.swim = null;
}

const GOALS = {
  near: (game, boss) => nextPlace(game, boss, heroNear(game, boss.x).x, shunsOpenPool(game, boss)),

  close: (game, boss) => closePlace(game, heroNear(game, boss.x).x, shunsOpenPool(game, boss)),
  middle: middleOf,
  leapEnd: (game, boss) => leapEndNear(game, boss.x),
};

// how long it takes to come about (render/fighters/false-naga-deep.js)
export const COMES_ABOUT = 12;

function turnedFor({ swim }, facing) {
  if (!swim) {
    return COMES_ABOUT;
  }

  return facing === swim.facing ? swim.turned + 1 : 0;
}

// rings go out over the long shape wherever it swims: the tell of everything it does
function swimTo(game, boss, { x, facing, down = 0 }, time) {
  const pool = poolOf(boss);
  const turned = turnedFor(pool, facing);
  pool.swim = { x, facing, down, turned, time: (pool.swim?.time ?? 0) + 1 };
  boss.x = x;
  boss.vx = 0;
  if (time % RING_EVERY === 0) {
    ringAt(game, x);
  }
}

export function goUnder(game, boss) {
  poolSplash(game, boss.x);
}

export function glide(game, boss, { glides }, time) {
  const pool = poolOf(boss);
  if (time === glides.from || !pool.trip) {
    const to = GOALS[glides.to](game, boss);
    pool.trip = { from: boss.x, to, heading: Math.sign(to - boss.x) || boss.facing };
  }

  const share = shareOf(glides, time);
  const x = swumTo(pool.trip, share);
  const facing = Math.sign(swumTo(pool.trip, share + 0.02) - x) || boss.facing;
  swimTo(game, boss, { x, facing }, time);
  boss.y = rowAt(game, x);
  if (time === glides.until) {
    pool.trip = null;
  }
}

// it sets out the way it will leap, over to the farther side
export function circle(game, boss, { circles }, time) {
  const pool = poolOf(boss);
  if (time === circles.from) {
    pool.trip = { from: boss.x, to: boss.x };
  }

  const { aside, down, turned } = circleAt(circles, time);
  const from = pool.trip?.from ?? boss.x;
  const heading = from > middleOf(game) ? -1 : 1;
  const facing = turned ? -heading : heading;
  swimTo(game, boss, { x: from + heading * aside, down, facing }, time);
  if (time === circles.until) {
    pool.trip = null;
  }
}

// the water boils where it will break out of it
const BOILS_EVERY = 8;

export function boil(game, boss, { boils }, time) {
  if ((time - boils.from) % BOILS_EVERY === 0) {
    boilAt(game, leapEndNear(game, boss.pool.trip?.from ?? boss.x));
  }
}

export const stepTo = (from, to, most) => from + Math.max(-most, Math.min(most, to - from));

export function sinkTo(game, boss, { depth }, time) {
  const pool = poolOf(boss);
  const sunk = depthAt(depth, time);
  if (pool.sunk > UNDER && sunk <= UNDER) {
    poolSplash(game, boss.x, { scale: 0.6, vol: 0.7 });
    boss.dripping = DRIPS;
  }

  pool.sunk = sunk;
  if (sunk < UNDER) {
    endSwim(game, pool);
  } else {
    pool.hpUnder = boss.hp;
  }
}

// it lets itself down, or stands up out of the water, a little each tick; a blow that pushed it off its
// place never keeps it from it
export function settleTo(
  game,
  boss,
  goal,
  { x = closePlace(game, boss.x), row, most = SWIMS_BACK } = {},
) {
  const pool = poolOf(boss);
  pool.sunk = stepTo(pool.sunk, goal, Math.max(SETTLES, pool.sunk * COMES_UP));
  if (pool.sunk < UNDER) {
    endSwim(game, pool);
  }

  boss.x = stepTo(boss.x, x, most);
  boss.y = stepTo(boss.y, row ?? rowAt(game, boss.x), HEAVES);
}

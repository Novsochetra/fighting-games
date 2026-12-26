import { leapEndNear } from './false-naga-places.js';
import { shareOf, smooth } from './false-naga-timeline.js';
import { plopAt } from './false-naga-water.js';

// the pool stands up over what is about to come out of it, and round what goes down in it: `high`, 0 to 1,
// is told anew on every tick it stands (render/fighters/false-naga-swell.js)
export function swellUp(game, { pool }, { x, high }) {
  pool.swell = { x, high, since: pool.swell?.since ?? game.tickCount, at: game.tickCount };
}

export function swellOf(game, { pool }) {
  const swell = pool?.swell;

  return swell && game.tickCount - swell.at <= 1 ? swell : null;
}

// foam runs off its foot on either side
const FOOT = 26;
const FOAMS_EVERY = 7;

const goalOf = (game, { x, pool }) => pool.trip?.to ?? x;
const GOALS = {
  leapEnd: (game, boss) => leapEndNear(game, boss.pool.trip?.from ?? boss.x),
};

// `swells` of a move: from when to when it stands, how high it gets, and over which place; `full` is when it
// stands highest, where it falls back again from what comes through it
export function swellBefore(game, boss, { swells }, time) {
  const { from, until, full = until, high, over } = swells;
  const x = (GOALS[over] ?? goalOf)(game, boss);
  const grown = smooth(shareOf({ from, until: full }, time));
  const fallen = time > full ? shareOf({ from: full, until }, time) : 0;
  swellUp(game, boss, { x, high: high * grown * (1 - fallen) });

  if (time <= full && (time - from) % FOAMS_EVERY === FOAMS_EVERY - 1) {
    const side = ((time - from) / FOAMS_EVERY) % 2 < 1 ? -1 : 1;
    plopAt(game, x + side * FOOT);
  }
}

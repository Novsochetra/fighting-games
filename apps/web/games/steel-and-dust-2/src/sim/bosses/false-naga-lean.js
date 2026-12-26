import { heroesOf } from '../coop/heroes.js';
import { stonesOf } from './false-naga-bank.js';
import { shownAt } from './false-naga-timeline.js';

// its neck sags, and falls over the stones, before it lies on them
const FALLS_AT = 8;
const LAYS = 13;
const [SAGS, FALLS, LIES, SLACK, WAKES, LIFTS] = [0, 1, 2, 3, 4, 5];
// it lies there and pants: its vents open and close, and its jaw hangs a little lower
const SPENT = [
  [19, LIES],
  [9, SLACK],
];
const SPENT_FOR = SPENT.reduce((total, [ticks]) => total + ticks, 0);
// as it lets go of the stones its eye burns again and it lifts its head
const STANDS_UP = 18;
const LETS_GO = [
  [0, 'rest', LIFTS],
  [5, 'rest', WAKES],
  [10, 'rise', 5],
  [14, 'idle', 0],
];

// a dark hero is lost before its vents while they are shut, so with one so far before it they stay open
const VENTS = [-10, 62];
const isBefore = ({ x, facing }, hero) =>
  (hero.x - x) * facing > VENTS[0] && (hero.x - x) * facing < VENTS[1];

// it lays its neck on the stones' edge, or keeps it there: once a tick, for as long as it rests
export function takeHold(game, boss) {
  const { pool } = boss;
  const time = pool.lean?.isHeld ? pool.lean.time + 1 : 0;
  const { row } = stonesOf(game, boss);
  const isWatched = heroesOf(game).some((hero) => isBefore(boss, hero));
  pool.lean = { row, time, isHeld: true, heldAt: game.tickCount, isWatched };
}

// nobody tells it to let go: it does when it has not taken hold again
export function letGo(game, { pool, move }) {
  const { lean } = pool;
  if (!lean || game.tickCount - lean.heldAt <= 1) {
    return;
  }

  lean.time = lean.isHeld ? 0 : lean.time + 1;
  lean.isHeld = false;
  if (lean.time >= STANDS_UP || move || pool.swim) {
    pool.lean = null;
  }
}

function spentFrame({ time, isWatched }) {
  if (isWatched) {
    return ['rest', LIES];
  }

  let left = (time - LAYS) % SPENT_FOR;
  const at = SPENT.findIndex(([ticks]) => (left -= ticks) < 0);

  return ['rest', SPENT[at][1]];
}

// how far the coil may still be from level with the stones as its neck comes down on them
const NEAR = 1;

export function leanFrame({ pool, move }) {
  const { lean } = pool;
  if (!lean) {
    return move?.leant ? ['rest', SAGS] : null;
  }

  if (!lean.isHeld) {
    return shownAt(LETS_GO, lean.time);
  }

  if (lean.time < FALLS_AT) {
    return ['rest', SAGS];
  }

  const { over = 0 } = pool;
  const isDown = lean.time >= LAYS && Math.abs(over) < NEAR;

  return isDown ? spentFrame(lean) : ['rest', FALLS];
}

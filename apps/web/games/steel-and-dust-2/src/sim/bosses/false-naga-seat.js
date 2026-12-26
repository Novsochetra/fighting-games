import { UNDER, stepTo } from './false-naga-swim.js';
import { stonesOf } from './false-naga-bank.js';
import { rowAt } from './false-naga-places.js';
import { depthAt } from './false-naga-timeline.js';

// its coil never goes further than this in a tick but in a dive or a leap, so that no drawing of it
// jumps as it takes the place of another
const MOST = 1.5;
// it comes about in this many ticks, its hood shut and its neck straight
export const COMES_ROUND = 6;

// in the open pool it stands lower than the paving and higher than the bank, and goes up or down till
// the top of its coil is level with the stones its blades will fall on
function liftedBy(game, boss) {
  const { x, move, moveTime } = boss;
  const row = rowAt(game, x);

  return row + (stonesOf(game, boss).row - row) * (depthAt(move.lifts, moveTime) / 100);
}

function rowOf(game, boss) {
  const { lean } = boss.pool;
  if (lean?.isHeld) {
    return lean.row;
  }

  return boss.move?.lifts ? liftedBy(game, boss) : rowAt(game, boss.x);
}

// told to turn and back again from one tick to the next, as one move leads on to the next, it stays
// as it is
function comeRound({ facing, pool }) {
  const isTurned = pool.faced !== undefined && pool.faced !== facing;
  const turns = pool.turning === COMES_ROUND ? 0 : COMES_ROUND;
  pool.turning = isTurned ? turns : Math.max(0, (pool.turning ?? 0) - 1);
  pool.faced = facing;
}

const isCarried = ({ swim, leap, sunk }) => Boolean(swim || leap) || sunk >= UNDER;

// `pool.seat`, where it is drawn, trails `boss`, which moves at once for the blows. Under the water it
// goes with it, and in a leap each drawing hangs by its own leg (false-naga-leap.js)
export function takeSeat(game, boss) {
  const { pool } = boss;
  if (!pool.seat || isCarried(pool)) {
    pool.seat = { ...(pool.leap?.seat ?? { x: boss.x, y: boss.y }) };
  } else {
    pool.seat.x = stepTo(pool.seat.x, boss.x, MOST);
    pool.seat.y = stepTo(pool.seat.y, rowOf(game, boss), MOST);
  }

  comeRound(boss);
  pool.over = pool.seat.y - stonesOf(game, boss).row;
}

const facedBy = ({ facing, pool }) => (pool?.turning > COMES_ROUND / 2 ? -facing : facing);

export function drawnAt(boss) {
  const { pool, x, y } = boss;
  const seat = pool?.seat ?? { x, y };

  return { x: seat.x, y: seat.y + (pool?.sunk ?? 0), facing: facedBy(boss) };
}

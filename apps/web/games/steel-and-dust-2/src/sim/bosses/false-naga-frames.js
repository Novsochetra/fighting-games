import { leanFrame } from './false-naga-lean.js';
import { falseNagaRisingFrame } from './false-naga-rise.js';
import { shownAt } from './false-naga-timeline.js';
import { falseNagaEndFrame } from './false-naga-end-frames.js';

// between its moves its neck goes forward and back again, and its hood with it
const STANDING = [
  [20, 0],
  [18, 1],
  [16, 0],
  [18, 2],
];
const STANDS = STANDING.reduce((total, [ticks]) => total + ticks, 0);

function standingFrame({ pool }) {
  let left = (pool?.still ?? 0) % STANDS;
  const at = STANDING.findIndex(([ticks]) => (left -= ticks) < 0);

  return ['idle', STANDING[at][1]];
}

// struck it is flung back, twists, and finds its balance: by the ticks of its stagger that are left, as
// that clock runs down
const REELS = [
  [0, 'hurt', 2],
  [6, 'hurt', 1],
  [13, 'hurt', 0],
];

function ownFrame(fighter) {
  if (fighter.surfacing > 0) {
    return falseNagaRisingFrame(fighter);
  }

  if (fighter.state === 'hurt') {
    return shownAt(REELS, fighter.stateTime);
  }

  return fighter.state === 'attack' && fighter.move?.shows
    ? shownAt(fighter.move.shows, Math.max(0, fighter.moveTime - 1))
    : standingFrame(fighter);
}

// it comes about with its neck straight and its hood shut, wherever it stands upright; a move that
// starts with a turn has not bent it yet
const COMES_ABOUT = ['rise', 1];
const BOWED = ['rise', 0];
const UPRIGHT = new Set(['idle', 'bolts', 'bite', 'call', 'rise', 'over']);
const NOT_YET_BENT = 8;

const comesRound = ({ pool, move, moveTime }, [strip]) =>
  pool?.turning > 0 &&
  !pool.leap &&
  (UPRIGHT.has(strip) || (Boolean(move) && moveTime <= NOT_YET_BENT));

export function falseNagaFrame(fighter) {
  if (fighter.yielding) {
    return fighter.pool?.turning > 0 ? BOWED : falseNagaEndFrame(fighter);
  }

  const frame = (fighter.pool && leanFrame(fighter)) || ownFrame(fighter);

  return comesRound(fighter, frame) ? COMES_ABOUT : frame;
}

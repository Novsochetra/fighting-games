import { falseNagaFrame } from './false-naga-frames.js';
import { yieldingFrame } from './yield-frames.js';

const RISE_STRIP_AT = [0, 0.5, 0.66, 0.82];
// he comes round on his two raised steps
const STEPS_ROUND = [3, 7];

export function turnTo(fighter, gap) {
  const { ticks, past } = fighter.def.turns;
  const side = gap >= 0 ? 1 : -1;
  if (!(fighter.turning > 0) && side !== fighter.facing && Math.abs(gap) > past) {
    fighter.turning = ticks;
  }

  if (fighter.turning > 0 && --fighter.turning === ticks >> 1) {
    fighter.facing = -fighter.facing;
  }
}

function risingFrame({ surfacing, def }) {
  const share = 1 - surfacing / def.surfaces.ticks;

  return ['rise', RISE_STRIP_AT.filter((at) => at <= share).length - 1];
}

// what one who wades plays where any other enemy would stand or lie, or null
export function wadingFrame(fighter) {
  if (fighter.def.inPools) {
    return falseNagaFrame(fighter);
  }

  if (fighter.yielding) {
    return yieldingFrame(fighter.yielding);
  }

  if (fighter.surfacing > 0) {
    return risingFrame(fighter);
  }

  const turns = fighter.turning > 0 && fighter.state !== 'attack' && fighter.state !== 'hurt';

  return turns
    ? ['walk', STEPS_ROUND[fighter.turning > fighter.def.turns.ticks >> 1 ? 0 : 1]]
    : null;
}

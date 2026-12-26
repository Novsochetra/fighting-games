import { holdsWaterBack } from './false-naga-freed.js';
import { shareOf } from './false-naga-timeline.js';
import { risenFor } from './rising.js';

// the machine drinks the healing water, and the island loses its gold till that is free. In hard steps,
// as no tone of a painting is a mixed one for long
const DRAINS = { from: 62, until: 114 };
const RETURNS = { from: 1, until: 45 };
const STEPS = 8;

const inSteps = (share) => Math.round(share * STEPS) / STEPS;

// how much of the gold is gone, 0 to 1. What is `later` loses it, and has it back, so many ticks after
// the rest
export function robbedShare(game, later = 0) {
  const boss = game?.boss;
  if (!boss?.def?.inPools) {
    return 0;
  }

  if (boss.surfacing > 0) {
    return inSteps(shareOf(DRAINS, risenFor(boss) - later));
  }

  if (holdsWaterBack(boss)) {
    return 1;
  }

  return boss.yielding.phase === 'rest'
    ? 0
    : inSteps(1 - shareOf(RETURNS, boss.yielding.time - later));
}

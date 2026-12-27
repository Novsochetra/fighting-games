import { clamp } from '../../lib/math.js';
import { holdsWaterBack } from '../../sim/bosses/false-naga-freed.js';
import { bossTurned } from '../../sim/brains/enemy/boss-kit.js';

const TURN_FADE = 60;
const turnedAt = new WeakMap();

const isTurnedOver = (game, boss) =>
  bossTurned(boss) && !holdsWaterBack(boss) && game.fighters.includes(boss);

// a boss turns as he falls under his kit's `phaseTwo.below` share of health, and a road's light, air
// and leaves come over to the second half of his fight by this one share, so they do it together
export function turnShare(game) {
  const boss = game?.boss;
  // a pair that rests is never taken off the road, as another boss is once he is down
  if (!isTurnedOver(game, boss) || boss.resting) {
    turnedAt.delete(boss);

    return 0;
  }

  if (!turnedAt.has(boss)) {
    turnedAt.set(boss, game.tickCount);
  }

  return clamp((game.tickCount - turnedAt.get(boss)) / TURN_FADE, 0, 1);
}

// one who yields and stays on the road takes the dark of his second half back as he bows
export function clearedShare({ yielding }) {
  if (!yielding) {
    return 0;
  }

  return yielding.phase === 'bow' ? clamp(yielding.time / TURN_FADE, 0, 1) : 1;
}

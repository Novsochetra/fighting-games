import { standStill, walk } from './movement.js';

const PACE_TICKS = 40;
const WATCH_TICKS = 18;
const CYCLE = 2 * (PACE_TICKS + WATCH_TICKS);

// a stalker paces to and fro at the edge of its pounce, slow and low, stopping to watch between
// its turns; it closes on a hero far off and springs back from one who closes on it
export function stalker(boss, { distance, pace }) {
  if (distance > 200) {
    walk(boss, 1, pace);
    return;
  }

  if (distance < 64) {
    walk(boss, -1, 1.3 * pace);
    return;
  }

  const ai = boss.ai;
  ai.stalk = ((ai.stalk ?? 0) + 1) % CYCLE;
  const step = ai.stalk % (PACE_TICKS + WATCH_TICKS);
  if (step >= PACE_TICKS) {
    standStill(boss);
    return;
  }

  walk(boss, ai.stalk < CYCLE / 2 ? 1 : -1, 0.7 * pace);
}

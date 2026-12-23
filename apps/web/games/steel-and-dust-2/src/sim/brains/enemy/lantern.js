import { AP_HEIGHT } from '../../../data/ap.js';
import { clamp } from '../../../lib/math.js';
import { flyAt, steerTo } from '../../bosses/ap-flight.js';
import { preyOf } from '../../bosses/ap-prey.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';

const KEEPS = 92;
const ROOM = 66;
const SWAY = { wide: 26, rate: 0.035 };
const PACE = 1.6;
// she goes over a hero's head, not through them
const OVERHEAD = { within: 40, height: 100 };

// a lantern on slow water: she drifts to and fro a jump away from the hero, never still, and crosses
// over their head when they crowd her against the edge of the court
export function lantern(boss, { game, pace }) {
  const { ai } = boss;
  const prey = preyOf(game, boss);
  const { min, max } = arenaBounds(game, boss);

  ai.driftSide ??= boss.x >= prey.x ? 1 : -1;
  const room = ai.driftSide > 0 ? max - prey.x : prey.x - min;
  if (room < ROOM) {
    ai.driftSide = -ai.driftSide;
  }

  const middle = clamp(prey.x + ai.driftSide * KEEPS, min + SWAY.wide, max - SWAY.wide);
  const x = middle + Math.sin(boss.animTime * SWAY.rate) * SWAY.wide;
  steerTo(boss, x, { most: PACE * pace });

  const crosses = Math.abs(boss.x - prey.x) < OVERHEAD.within;
  flyAt(boss, crosses ? OVERHEAD.height : AP_HEIGHT.drift);
  Object.assign(boss, { state: 'walk', walkDirection: boss.vx * boss.facing >= 0 ? 1 : -1 });
}

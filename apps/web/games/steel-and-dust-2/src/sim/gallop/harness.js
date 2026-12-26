import { BOAT_KINDS } from '../../data/boats.js';
import { HARNESS } from '../../data/gallop-boarding.js';
import { sail } from '../hazards/boat-motion.js';

// the raft a buffalo draws keeps off behind the heroes' own for a while, surging with each of its
// pulls, before it comes on: this puts back what it has gone too far this tick
export function holdBack(game, boat) {
  const { puller } = BOAT_KINDS[boat.kind];
  const drawn = boat.drawn ?? 0;
  if (!puller || boat.side > 0 || boat.freed || drawn >= HARNESS.ticks) {
    return;
  }

  const surge = Math.round(HARNESS.surge * (1 - Math.cos(drawn * HARNESS.rate)) * 0.5);
  const furthest = boat.target.x - HARNESS.gap - boat.width + surge;
  if (boat.x > furthest) {
    sail(game, boat, furthest - boat.x);
    boat.drawn = drawn + 1;
  }
}

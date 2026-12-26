import { GALLOP_PACE, RAFT_BOB } from '../../data/gallop-run.js';
import { dipOf } from './weight.js';

// the knock as the raft meets the landing: how long it rocks, by how much, and how fast
const BUMP = { ticks: 44, lift: 2.5, rate: 0.5 };

function knockOf({ bump }) {
  if (bump === undefined || bump >= BUMP.ticks) {
    return 0;
  }

  return BUMP.lift * Math.sin(bump * BUMP.rate) * (1 - bump / BUMP.ticks);
}

// how far the rafts and all who stand on them are lifted this tick, in half px so nothing blurs
export function bobOf(game, gallop) {
  const { run } = gallop;
  const { rates, shares, most } = RAFT_BOB;
  const swell = rates.reduce(
    (sum, rate, i) => sum + shares[i] * Math.sin(game.tickCount * rate),
    0,
  );
  const share = Math.min(1, run.speed / GALLOP_PACE.full);

  return Math.round((swell * most * share + knockOf(run) + dipOf(gallop)) * 2) / 2 || 0;
}

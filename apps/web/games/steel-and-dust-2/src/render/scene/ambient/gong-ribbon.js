import { drawBatRibbon } from './bat-ribbon.js';

// columns a tick its first bats get on by
const PACE = 1.4;

// a ribbon of bats that nobody sees until the Gong Bearer has beaten his call: they pour out from
// behind what stands before them at `from`, and fly to the left from there on
export function drawGongRibbon(painter, air) {
  const { effect, game } = air;
  if (!Number.isFinite(game?.gongCalledAt)) {
    return;
  }

  const flown = Math.floor((game.tickCount - game.gongCalledAt) * PACE);
  const span = [Math.max(0, effect.from - flown), effect.from];

  drawBatRibbon(painter, { ...air, effect: { ...effect, span } });
}

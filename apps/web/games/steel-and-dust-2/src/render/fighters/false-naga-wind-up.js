import { stonesOf } from '../../sim/bosses/false-naga-bank.js';
import { lanesOf } from '../../sim/hazards/false-naga-wave.js';
import { drawWetLane } from '../fx/false-naga-lane.js';
import { isBossWindingUp } from './windup.js';

// how far the wave of its blades will roll, told by water and wet stone
export function drawWindUp(painter, { game, view, fighter }) {
  const { move } = fighter;
  if (!isBossWindingUp(fighter) || !move.slaps) {
    return;
  }

  const { row } = stonesOf(game, fighter);
  const progress = fighter.moveTime / move.startup;
  for (const { blades, to } of lanesOf(game, fighter)) {
    const wet = { lane: { from: blades, to }, row, progress, tick: game.tickCount };
    drawWetLane(painter, view.fxSheets, wet);
  }
}

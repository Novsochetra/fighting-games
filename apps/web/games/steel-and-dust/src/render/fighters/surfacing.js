import { SURFACE_TICKS } from '../../sim/stage/surfacing.js';

// he comes up from this far down, where the water hides all of him
const DEPTH = 60;
const REACH = 200;
// he rises out of the water in front of the deck, whose face runs this far below its walking line:
// cut off at its lip, half of him rose out of the tower's stone plinth in a flat line
const WATER_LINE = 11;

export function surfacingDrop(fighter) {
  return Math.round((DEPTH * fighter.surfacing) / SURFACE_TICKS);
}

// a boss coming up out of the water (sim/stage/surfacing.js) is drawn as far down as he has still
// to rise, and nothing of him shows below the water's line
export function drawSurfacing(painter, fighter, draw) {
  if (!(fighter.surfacing > 0)) {
    draw();
    return;
  }

  const { context } = painter;

  context.save();
  context.beginPath();
  context.rect(fighter.x - REACH, fighter.y + WATER_LINE - REACH * 2, REACH * 2, REACH * 2);
  context.clip();
  context.translate(0, surfacingDrop(fighter));
  draw();
  context.restore();
}

import { SURFACE_TICKS } from '../../sim/stage/surfacing.js';

// he comes up from this far down, where the deck's edge hides all of him
const DEPTH = 48;
const REACH = 200;
// the deck's lip stands a little below its walking line
const LIP = 2;

export function surfacingDrop(fighter) {
  return Math.round((DEPTH * fighter.surfacing) / SURFACE_TICKS);
}

// a boss coming up out of the water (sim/stage/surfacing.js) is drawn as far down as he has still
// to rise, and nothing of him shows below the deck's edge
export function drawSurfacing(painter, fighter, draw) {
  if (!(fighter.surfacing > 0)) {
    draw();
    return;
  }

  const { context } = painter;

  context.save();
  context.beginPath();
  context.rect(fighter.x - REACH, fighter.y + LIP - REACH * 2, REACH * 2, REACH * 2);
  context.clip();
  context.translate(0, surfacingDrop(fighter));
  draw();
  context.restore();
}

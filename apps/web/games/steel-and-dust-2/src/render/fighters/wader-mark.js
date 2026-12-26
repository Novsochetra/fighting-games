import { stoneInWay } from '../../sim/combat/shelter.js';
import { drawDangerZone } from './danger-zone.js';
import { drawFalseNagaMark } from './false-naga.js';
import { waterlineOf } from './wading.js';
import { isBossWindingUp } from './windup.js';

const OVER_WATER = 2;
const REACH = 240;
// a stone's near face is found to within so many pixels
const FACE = 4;

// how far the floor he strikes is open on one side of him, up to the first stone that stands over it
function openTo(terrain, fighter, facing) {
  const stone = stoneInWay(terrain, { ...fighter, facing }, REACH);

  return stone ? stone.x - facing * FACE : fighter.x + facing * REACH;
}

export function markSpan(terrain, fighter) {
  return [openTo(terrain, fighter, -1), openTo(terrain, fighter, 1)];
}

// only the mark of what one who wades is about to strike lies on the road itself, or on the water over
// it, and never across a stone that will take the blow
export function drawWaderMark(painter, { game, view, fighter }) {
  if (fighter.def.inPools) {
    drawFalseNagaMark(painter, { game, view, fighter });

    return;
  }

  if (!isBossWindingUp(fighter)) {
    return;
  }

  const water = waterlineOf(game.terrain, fighter) - OVER_WATER;
  const floor = Math.min(fighter.y, water);
  const [left, right] = markSpan(game.terrain, fighter);
  const { context } = painter;

  context.save();
  context.beginPath();
  context.rect(left, 0, right - left, fighter.y + 16);
  context.clip();
  drawDangerZone(painter, fighter, game.tickCount, floor);
  context.restore();
}

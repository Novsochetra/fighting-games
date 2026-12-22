import { giveOf, toppleSpan } from '../../data/topples.js';
import { waterLevelAt } from '../../sim/stage/water-level.js';
import { floorBelow, waterAt } from '../../sim/stage/terrain.js';
import { drawDangerMark } from './danger-mark.js';

const STEP = 8;
// over water it lies this far up, clear of the waves painted in front of the heroes, and a row deeper
const OVER_WATER = 4;

function dangerOf(topple) {
  if (topple.state === 'giving') {
    return 0.6 + (0.2 * topple.time) / giveOf(topple);
  }

  return { leaning: 0.35, falling: 1 }[topple.state] ?? 0;
}

// on the floor, or on the water a wader stands in, which would hide it
function placeOf(game, topple, x) {
  const floor = floorBelow(game.terrain, x, topple.y);
  const level = waterLevelAt(game, x);

  return level === null || floor < level
    ? { y: floor }
    : { y: level - OVER_WATER, depth: OVER_WATER };
}

export function drawToppleDanger(painter, { topple, game }) {
  const strength = dangerOf(topple);
  if (!strength) {
    return;
  }

  const { from, to } = toppleSpan(topple);
  const lit = (game.tickCount >> (topple.state === 'leaning' ? 4 : 2)) & 1;

  for (let x = from; x < to; x += STEP) {
    if (!waterAt(game.terrain, x + STEP / 2)) {
      const place = placeOf(game, topple, x + STEP / 2);
      drawDangerMark(painter, { x, ...place, width: STEP, strength, lit });
    }
  }
}

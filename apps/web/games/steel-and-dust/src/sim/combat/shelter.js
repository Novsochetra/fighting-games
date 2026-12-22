import { floorBelow } from '../stage/terrain.js';

const STEP = 4;
// a stone this much over the causeway stops a swing at chest height
const STOPS = 12;
// no further up than this is a stone on the road rather than a deck over it
const TALLEST = 40;

const topAt = (terrain, x, y) => floorBelow(terrain, x, y - TALLEST);

// the near face of the first stone a level swing would strike, within `reach` of the swinger, or
// null: whoever crouches in its lee is out of the club's way
export function stoneInWay(terrain, { x, y, facing }, reach) {
  for (let step = STEP; step <= reach; step += STEP) {
    const at = x + facing * step;
    if (topAt(terrain, at, y) <= y - STOPS) {
      return { x: at, top: topAt(terrain, at, y) };
    }
  }

  return null;
}

export function isSheltered(terrain, attacker, target) {
  if (!attacker.move?.sheltered) {
    return false;
  }

  const stone = stoneInWay(terrain, attacker, Math.abs(target.x - attacker.x));

  return stone !== null && target.y > stone.top;
}

import { FENCE } from '../../data/lake-hazards.js';
import { STEP_UP, floorBelow } from '../stage/terrain.js';

const { halfWidth } = FENCE;

// whoever stands on the floor a fence stands on, or would come down there beside it
export function sharesFloor({ terrain }, fence, { y }) {
  return [-halfWidth, 0, halfWidth].every((along) => {
    const floor = floorBelow(terrain, fence.x + along, y - STEP_UP);

    return Math.abs(floor - fence.y) <= STEP_UP;
  });
}

// a road's own fences are placed to shut it at every height, but for one with a deck over it that leads
// past it (`ownFloor`): on the road over it nobody would see what stopped him. A raider gets over such
// stakes (brains/enemy/stakes.js): none of them breaks any down, so with the hero past them he would walk
// on the spot there, and his wave never end
export const letsRaidersBy = ({ ownFloor }) => Boolean(ownFloor);

export const passesStakes = (game, fence, fighter) =>
  letsRaidersBy(fence) && (fighter.side === 'enemy' || !sharesFloor(game, fence, fighter));

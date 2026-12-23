import { FENCE } from '../../data/lake-hazards.js';
import { STEP_UP, floorBelow } from '../stage/terrain.js';

const { halfWidth } = FENCE;

// whoever stands on the floor a hurdle stands on, or would come down there beside it
export function sharesFloor({ terrain }, hurdle, { y }) {
  return [-halfWidth, 0, halfWidth].every((along) => {
    const floor = floorBelow(terrain, hurdle.x + along, y - STEP_UP);

    return Math.abs(floor - hurdle.y) <= STEP_UP;
  });
}

// a road's own fences are placed to shut it at every height, but for one with a deck over it that leads
// past it (`ownFloor`), and a hurdle stands wherever its bearer fell: on the road over it or under it
// nobody would see what stopped him. A raider gets over such stakes (brains/enemy/stakes.js): none of them
// breaks any down, so with the hero past them he would walk on the spot there, and his wave never end
export const letsRaidersBy = ({ hurdle, ownFloor }) => Boolean(hurdle || ownFloor);

export const passesHurdle = (game, fence, fighter) =>
  letsRaidersBy(fence) && (fighter.side === 'enemy' || !sharesFloor(game, fence, fighter));

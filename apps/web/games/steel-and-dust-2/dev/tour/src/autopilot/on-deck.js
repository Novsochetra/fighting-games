import { isConvoy, isOver } from '../../../../src/sim/hazards/boat-motion.js';
import { STEP_UP, floorBelow, waterAt } from '../../../../src/sim/stage/terrain.js';

const MIDDLE = 10;
// the furthest deck the hero jumps to from the one he is on
const JUMP_REACH = 80;

const REACH_UP = 16;

const hasFloor = (terrain, x, y) => floorBelow(terrain, x, y - REACH_UP) <= y + STEP_UP;

// a lake crossed on one deck, which waits for all, and which nobody leaves on the way
export const isOneDeckLake = (terrain, x) => waterAt(terrain, x)?.footing !== undefined;

// that deck is floor like the road, so there is a gap only where nothing lies under the feet; onto any
// other boat he jumps, as over any water
export const gapAhead = ({ player, terrain }, x) =>
  waterAt(terrain, x) !== null && !(isOneDeckLake(terrain, x) && hasFloor(terrain, x, player.y));

export function canJumpTo({ player, terrain }, x) {
  if (!isOneDeckLake(terrain, x)) {
    return true;
  }

  for (let step = 0; step <= JUMP_REACH; step += 8) {
    if (hasFloor(terrain, x + player.facing * step, player.y)) {
      return true;
    }
  }

  return false;
}

// the deck he is on, until it has landed: there is nowhere to walk on to from it
function deckUnderWay({ boats, player, terrain }) {
  const boat = boats.find((one) => isConvoy(one) && isOver(one, player));

  return boat && boat.x < boat.mooring && isOneDeckLake(terrain, player.x) ? boat : null;
}

// which way to go to stand in the middle of it (0: he is there), or null when he is over none
export function wayToMiddle(game) {
  const boat = deckUnderWay(game);
  if (!boat) {
    return null;
  }

  const gap = boat.x + boat.width / 2 - game.player.x;

  return Math.abs(gap) <= MIDDLE ? 0 : Math.sign(gap);
}

import { floorBelow } from '../stage/terrain.js';

// a pickup's middle lies this far over the floor (pickups.js)
const LIES_OVER = 6;
const NEAR = 1;

const isOn = ({ x, y, halfWidth }, thing, over = 0) =>
  Math.abs(thing.x - x) <= halfWidth && Math.abs(thing.y + over - y) <= NEAR;

// a chest already open goes down as it is, its lid up and nothing left to spill
function dropChest(game, chest) {
  if (chest.spilled) {
    chest.y = floorBelow(game.terrain, chest.x, chest.y + NEAR);
  } else {
    Object.assign(chest, { landedAt: null, vy: 0 });
  }
}

// a floor has gone from under whatever lay on it: once at rest a coin, a ration or a chest looks for no
// floor again, so each is told to fall. `floor` is the middle of what went, its row and half its width
export function dropWithFloor(game, floor) {
  for (const piece of game.loot.filter((each) => !each.carrier && isOn(floor, each))) {
    Object.assign(piece, { landed: false, rolling: false, vy: 0 });
  }

  for (const pickup of game.pickups.filter((each) => isOn(floor, each, LIES_OVER))) {
    Object.assign(pickup, { landed: false, vy: 0 });
  }

  for (const chest of game.chests.filter((each) => each.landedAt !== null && isOn(floor, each))) {
    dropChest(game, chest);
  }
}

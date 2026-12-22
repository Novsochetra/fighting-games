import { drownedSpan } from '../../hazards/flood-shore.js';
import { STEP_UP, floorBelow, waterAt } from '../../stage/terrain.js';
import { leap } from './hop.js';

// a raider leaps from no further back from the water than this, and comes down this far past it
const LEAP_LOOKAHEAD = 12;
const LAND_IN = 10;
// the widest stretch of open water between two decks a raider leaps
const DECK_LEAP = 64;

const hasFloor = (terrain, x, y) => floorBelow(terrain, x, y) - y <= STEP_UP;

// on a lake it leaps from deck to deck: to the next one within reach, or not at all
function nextDeck(terrain, { x, y }, side) {
  for (let step = LEAP_LOOKAHEAD; step <= LEAP_LOOKAHEAD + DECK_LEAP; step++) {
    if (hasFloor(terrain, x + side * step, y)) {
      return x + side * (step + LAND_IN);
    }
  }

  return null;
}

// only a raider walking toward `targetX` with a moat in the way leaps it; one backing off stops at
// the edge. Returns the spot on the far bank it leaps to, or null
export function planLeap(terrain, raider, targetX) {
  if (raider.state !== 'walk' || raider.walkDirection <= 0) {
    return null;
  }

  const side = raider.facing;
  const ahead = raider.x + side * LEAP_LOOKAHEAD;
  const water = waterAt(terrain, ahead) ?? drownedSpan(terrain, ahead);

  if (!water || hasFloor(terrain, ahead, raider.y)) {
    return null;
  }

  if (water.lake) {
    return nextDeck(terrain, raider, side);
  }

  const [nearEdge, farEdge] = side > 0 ? [water.from, water.to] : [water.to, water.from];

  return side * (targetX - nearEdge) > 0 ? farEdge + side * LAND_IN : null;
}

export function tryLeap(game, raider, targetX) {
  const toX = planLeap(game.terrain, raider, targetX);

  if (toX === null) {
    return false;
  }

  leap(game, raider, toX);

  return true;
}

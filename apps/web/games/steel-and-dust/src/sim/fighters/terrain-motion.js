import {
  STEP_UP,
  floorBelow,
  footingNear,
  groundAt,
  isWall,
  platformUnder,
  waterAt,
} from '../stage/terrain.js';

// a flat road keeps the old arithmetic exactly, so every helper here leaves it alone
export function isFlat(terrain) {
  return !terrain.heights && !terrain.platforms.length;
}

// on a flat road everyone is on one level, whatever their feet say
export function onOneLevel(terrain, first, second) {
  return isFlat(terrain) || Math.abs(first.y - second.y) <= STEP_UP;
}

export function floorUnder(terrain, fighter) {
  return floorBelow(terrain, fighter.x, fighter.y);
}

// a teleport lands on the ground of the spot it reaches; over a lake, on the nearest deck
export function placeOnGround(terrain, fighter) {
  if (isFlat(terrain)) {
    return;
  }

  if (waterAt(terrain, fighter.x)?.lake) {
    fighter.x = footingNear(terrain, fighter.x);
    fighter.y = floorBelow(terrain, fighter.x, -Infinity);
    return;
  }

  fighter.y = groundAt(terrain, fighter.x);
}

const ON_FOOT = new Set(['idle', 'walk', 'run']);

export function leaveGround(fighter) {
  fighter.airborne = true;
  if (ON_FOOT.has(fighter.state)) {
    fighter.state = 'air';
  }
}

// a fighter on its feet keeps them on slopes and small steps and falls off anything taller;
// raiders walking in from off screen stay on the ground whatever it does, and the ultimate places
// the hero itself
export function followFloor(terrain, fighter) {
  if (isFlat(terrain) || fighter.airborne || fighter.state === 'ult') {
    return;
  }

  if (fighter.entering) {
    fighter.y = groundAt(terrain, fighter.x);
    return;
  }

  const floor = floorBelow(terrain, fighter.x, fighter.y);
  if (floor - fighter.y > STEP_UP) {
    leaveGround(fighter);
  } else {
    fighter.y = floor;
  }
}

// feet on the road or a deck stop at the edge of the water; only a body in the air can come down
// in it. A deck over the water is floor like the road, and a boat moored against another or the
// bank is walked onto. The hero can walk off a gully's edge and fall in: it has no water to warn him
function wadesIn(terrain, fighter, toX) {
  const water = waterAt(terrain, toX);
  if (fighter.airborne || water === null || (water.gully && fighter.side === 'player')) {
    return false;
  }

  return floorBelow(terrain, toX, fighter.y) - fighter.y > STEP_UP;
}

// a rise taller than a step, measured from where the feet were, or the edge of a moat sends the
// fighter back to where it stood; returns the side it ran into, or 0
export function blockWall(terrain, fighter, from) {
  if (isFlat(terrain) || fighter.entering || fighter.x === from.x) {
    return 0;
  }

  if (!isWall(terrain, fighter.x, from.y) && !wadesIn(terrain, fighter, fighter.x)) {
    return 0;
  }

  const side = Math.sign(fighter.x - from.x);
  fighter.x = from.x;

  return side;
}

// pushes and pulls stop at the face of a step and keep a fighter on its feet on a slope
export function nudge(terrain, fighter, distance) {
  if (isFlat(terrain)) {
    fighter.x += distance;
    return;
  }

  const toX = fighter.x + distance;
  if (!isWall(terrain, toX, fighter.y) && !wadesIn(terrain, fighter, toX)) {
    fighter.x = toX;
    followFloor(terrain, fighter);
  }
}

// stepping off the top of a platform: one pixel below it, the floor under it takes over. A boat's
// deck is no platform to step off: under it is the lake
export function dropThrough(game, fighter) {
  const { terrain } = game;
  if (!terrain.platforms.length || fighter.airborne) {
    return false;
  }

  const platform = platformUnder(terrain, fighter.x, fighter.y);
  if (!platform || platform.afloat) {
    return false;
  }

  Object.assign(fighter, { y: platform.y + 1, vy: 0, airborne: true, state: 'air' });

  return true;
}

import { isFlat, onOneLevel } from '../../fighters/terrain-motion.js';
import { missionOf } from '../../stage/mission.js';
import { isUnder } from '../../stage/deck-entry.js';
import {
  STEP_UP,
  faceAhead,
  floorBelow,
  groundAt,
  platformUnder,
  waterAt,
} from '../../stage/terrain.js';
import { keepWalking } from './brink.js';
import { HOP_REACH, drop, hop, isResting } from './hop.js';
import { landingSpot } from './landing-spot.js';
import { tryLeap } from './leap.js';
import { standsInLine } from './one-by-one.js';
import { planRoofLeap } from './roof-leap.js';
import { heroNear } from '../../coop/heroes.js';

// how close the hero must be for a raider to hop up to him or drop down to him
const HOP_RANGE = 40;
const DROP_RANGE = 70;
// a raider walking at the hero starts its hop this far before a face, while it still has room
const WALL_LOOKAHEAD = 16;
// a hop comes down this far past the edge it goes over, clear of the lip
const LAND_IN = 10;
const LEDGE_LOOK = 4;
const DROP = Object.freeze({ action: 'drop' });

// a little past the edge, or straight up when the raider already stands past that spot
function landingX(x, edgeX, side) {
  const spot = edgeX + side * LAND_IN;

  return side * (spot - x) > 0 ? spot : x;
}

// the near end of the platform the hero stands on, or the face of the bank he stands on; null
// when the way to him is only a slope to walk up
function edgeUnder(terrain, raider, hero, side) {
  const platform = platformUnder(terrain, hero.x, hero.y);
  if (platform) {
    return { edgeX: side > 0 ? platform.x : platform.x + platform.width, faceX: null };
  }

  const faceX = faceAhead(terrain, raider, side, Math.abs(hero.x - raider.x));

  return faceX === null ? null : { edgeX: faceX, faceX };
}

function hopUp(terrain, { raider, hero, reach }) {
  const dx = hero.x - raider.x;
  const rise = raider.y - hero.y;
  if (rise > reach || Math.abs(dx) >= HOP_RANGE) {
    return null;
  }

  const side = Math.sign(dx) || raider.facing;
  const edge = edgeUnder(terrain, raider, hero, side);
  if (!edge) {
    return null;
  }

  return { action: 'hop', toX: landingX(raider.x, edge.edgeX, side), faceX: edge.faceX, rise };
}

// stones that stand alone in a lake (`loneStones`) are left only for a deck passing under them
const isOverOpenLake = (terrain, { x, y }) =>
  Boolean(waterAt(terrain, x)?.loneStones) &&
  floorBelow(terrain, x, y + 1) === groundAt(terrain, x);

// no raider of a road that keeps them dry (`raidersKeepDry`) lets himself down into deep water
const isOverFlood = (terrain, { x, y }, road) =>
  Boolean(road?.raidersKeepDry) && isUnder(terrain, x, floorBelow(terrain, x, y + 1));

function dropDown(terrain, { raider, hero, road }) {
  const platform = platformUnder(terrain, raider.x, raider.y);
  if (!platform || Math.abs(hero.x - raider.x) >= DROP_RANGE) {
    return null;
  }

  if (isOverFlood(terrain, raider, road)) {
    return null;
  }

  return !platform.afloat && isOverOpenLake(terrain, raider) ? null : DROP;
}

// only a raider walking at the hero hops a face; one backing away stops at it, as at a screen edge
function hopWall(terrain, raider, reach) {
  if (raider.state !== 'walk' || raider.walkDirection <= 0) {
    return null;
  }

  const side = raider.facing;
  const faceX = faceAhead(terrain, raider, side, Math.max(WALL_LOOKAHEAD, raider.ai?.atBrink ?? 0));
  if (faceX === null) {
    return null;
  }

  // the column just past where the face begins, on either side
  const rise = raider.y - groundAt(terrain, faceX + side / 2);

  return rise > reach ? null : { action: 'hop', toX: faceX + side * LAND_IN, faceX, rise };
}

// a melee raider backing off to its spacing stops at the lip of a drop, as at a screen edge,
// rather than stepping off a ledge it just climbed
export function ledgeBehind(terrain, raider) {
  if (isFlat(terrain)) {
    return false;
  }

  const behindX = raider.x - raider.facing * LEDGE_LOOK;

  return floorBelow(terrain, behindX, raider.y) - raider.y > STEP_UP;
}

// a road whose crew leaps higher says so (`crew.climbs`)
const tallestFace = (road) => road?.crew?.climbs ?? HOP_REACH;

// melee raiders follow the hero up and down; ranged ones keep their distance and perch instead, but
// for a roof
function changeLevel(terrain, raider, hero, road) {
  if (hero.airborne || onOneLevel(terrain, raider, hero)) {
    return null;
  }

  const roofward = planRoofLeap(terrain, raider, { hero, road });
  if (roofward || raider.def.ranged) {
    return roofward;
  }

  return raider.y > hero.y
    ? hopUp(terrain, { raider, hero, reach: tallestFace(road) })
    : dropDown(terrain, { raider, hero, road });
}

// { action: 'hop', toX, faceX, rise }, { action: 'drop' } or null
export function planClimb(terrain, raider, hero, road) {
  return changeLevel(terrain, raider, hero, road) ?? hopWall(terrain, raider, tallestFace(road));
}

// on a road that asks (`crew.apart`) nobody leaps up to where one just like him stands or comes down
function isTwinThere(game, raider, { toX, rise }) {
  const apart = missionOf(game).crew?.apart ?? 0;

  return game.fighters.some(
    (other) =>
      other !== raider &&
      other.kind === raider.kind &&
      other.state !== 'ko' &&
      Math.abs(other.x - toX) < apart &&
      other.y < raider.y - rise + STEP_UP,
  );
}

// runs before a raider's own brain and returns true when it hopped or dropped instead
export function tryClimb(game, raider) {
  if (isFlat(game.terrain)) {
    return false;
  }

  keepWalking(raider);
  if (isResting(raider)) {
    raider.ai.hopWait--;
    return standsInLine(game, raider, planClimb);
  }

  if (tryLeap(game, raider, heroNear(game, raider.x).x)) {
    return true;
  }

  if (standsInLine(game, raider, planClimb)) {
    return true;
  }

  const plan = planClimb(game.terrain, raider, heroNear(game, raider.x), missionOf(game));
  if (!plan) {
    return false;
  }

  if (plan.action === 'drop') {
    return drop(game, raider);
  }

  if (isTwinThere(game, raider, plan)) {
    return false;
  }

  const toX = landingSpot(game, raider, plan) ?? plan.toX;
  hop(game, raider, { ...plan, toX });
  raider.ai.landsAt = toX;

  return true;
}

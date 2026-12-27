import { GRAVITY } from '../../fighters/physics.js';
import { hasFloorToward } from '../../fighters/reach.js';
import { gapOfFriends } from '../../fighters/separate.js';
import { missionOf } from '../../stage/mission.js';
import { STEP_UP, floorBelow, isWall } from '../../stage/terrain.js';
import { isResting } from './hop.js';
import { standStill } from './movement.js';

// ticks ahead he sees one come down on him, and how much of the room two men keep is enough then
const LOOKS_AHEAD = 30;
const ENOUGH = 0.7;
const PACE = 1.7;

// where one in the air comes down if he goes on as he falls, or null while that is a long way off
function landingOf(terrain, { x, y, vx, vy }) {
  const at = { x, y, vy };
  for (let i = 0; i < LOOKS_AHEAD; i++) {
    at.x += vx;
    const floor = floorBelow(terrain, at.x, at.y);
    at.vy += GRAVITY;
    at.y += at.vy;
    if (at.y >= floor) {
      return { x: at.x, y: floor };
    }
  }

  return null;
}

// one who hops or leaps has chosen a free spot already (landing-spot.js)
const hasSpot = (one) => isResting(one) && Boolean(one.ai.landsAt);
const falls = (one) =>
  one.side === 'enemy' && one.state === 'air' && !one.def.boss && !hasSpot(one);

function comesDownOn(game, raider, road) {
  for (const one of game.fighters) {
    const isComing = one !== raider && falls(one);
    const spot = isComing ? landingOf(game.terrain, one) : null;
    const isHere = spot && Math.abs(spot.y - raider.y) <= STEP_UP;
    const away = isHere ? Math.abs(spot.x - raider.x) : Infinity;
    if (away < gapOfFriends(one, raider, road) * ENOUGH) {
      return { one, x: spot.x, needs: gapOfFriends(one, raider, road) * ENOUGH };
    }
  }

  return null;
}

function roomToward(terrain, road, raider, { way, most }) {
  let room = 0;
  while (room < most) {
    const at = { ...raider, x: raider.x + way * room };
    if (isWall(terrain, at.x + way * PACE, at.y) || !hasFloorToward(terrain, road, at, way)) {
      break;
    }

    room += PACE;
  }

  return room;
}

// to the side he stands on, or across where he would not get clear of him there
function wayOut({ terrain }, road, raider, { x, needs }) {
  const side = Math.sign(raider.x - x) || -raider.facing;
  const away = Math.abs(raider.x - x);
  const near = roomToward(terrain, road, raider, { way: side, most: needs - away });
  const far = roomToward(terrain, road, raider, { way: -side, most: needs + away }) - 2 * away;

  return near >= needs - away || near >= far ? side : -side;
}

// on a road that asks for it (`makesRoom` on its mission) one who stands where another comes down from a roof steps
// aside before he lands. He makes up his mind once, or he would tread from side to side
export function makesRoom(game, raider) {
  const road = missionOf(game);
  const spot = road.makesRoom ? comesDownOn(game, raider, road) : null;
  if (!spot) {
    raider.ai.makesWay = null;
    return false;
  }

  if (raider.ai.makesWay?.one !== spot.one) {
    raider.ai.makesWay = { one: spot.one, way: wayOut(game, road, raider, spot) };
  }

  const { way } = raider.ai.makesWay;
  if (roomToward(game.terrain, road, raider, { way, most: PACE }) > 0) {
    Object.assign(raider, { state: 'walk', vx: way * PACE, walkDirection: way * raider.facing });
  } else {
    standStill(raider);
  }

  return true;
}

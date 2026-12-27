import { gapOfFriends } from '../../fighters/separate.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { ridesBoat } from '../../hazards/boat-motion.js';
import { missionOf } from '../../stage/mission.js';

const ONSTAGE = new Set(['idle', 'walk', 'attack', 'hurt', 'down', 'getup']);

// one quicker than the man before him would walk on inside him all the way to their places
const FALLS_BACK = 0.5;

// how quick he comes on: no quicker than whoever walks close before him, on a road whose raiders keep apart, but
// for one whose turn it is
export function paceBehind(game, raider) {
  const road = missionOf(game);
  const isClose = (one) => {
    const ahead = (one.x - raider.x) * raider.facing;

    return (
      one !== raider &&
      one.side === 'enemy' &&
      one.state === 'walk' &&
      !one.airborne &&
      one.facing === raider.facing &&
      ahead > 0 &&
      ahead < gapOfFriends(one, raider, road) &&
      onOneLevel(game.terrain, one, raider)
    );
  };

  return road.raidersApart && !raider.hasToken && game.fighters.some(isClose) ? FALLS_BACK : 1;
}

const isOnCart = (game, raider) =>
  game.boats.some((boat) => boat.raiders && ridesBoat(boat, raider));

const comesOnBefore = (raider, one) =>
  one.state === 'walk' && one.walkDirection !== -1 && one.facing === raider.facing;

// whoever stands close before him bars his way, or he would tread on the spot at that man's back: on the narrow
// stage of a cart or a boat even one with his turn to strike waits behind, for there is no way round there
export function isBarred(game, raider) {
  const road = missionOf(game);
  const isCart = Boolean(road.raidersApart) && isOnCart(game, raider);
  if (!road.raidersApart || (raider.hasToken && !isCart)) {
    return false;
  }

  return game.fighters.some((one) => {
    const ahead = (one.x - raider.x) * raider.facing;

    return (
      one !== raider &&
      one.side === 'enemy' &&
      ONSTAGE.has(one.state) &&
      (isCart || !(one.posted || comesOnBefore(raider, one))) &&
      ahead > 0 &&
      ahead < gapOfFriends(one, raider, road) &&
      onOneLevel(game.terrain, one, raider)
    );
  });
}

// one who throws backs off no further than whoever stands behind him
export function isBackedUp(game, raider) {
  const road = missionOf(game);
  if (!road.raidersApart) {
    return false;
  }

  return game.fighters.some((one) => {
    const behind = (raider.x - one.x) * raider.facing;

    return (
      one !== raider &&
      one.side === 'enemy' &&
      ONSTAGE.has(one.state) &&
      behind > 0 &&
      behind < gapOfFriends(one, raider, road) &&
      onOneLevel(game.terrain, one, raider)
    );
  });
}

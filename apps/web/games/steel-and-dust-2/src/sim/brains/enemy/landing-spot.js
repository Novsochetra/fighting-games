import { heroNear } from '../../coop/heroes.js';
import { gapOfFriends } from '../../fighters/separate.js';
import { missionOf } from '../../stage/mission.js';
import { STEP_UP, floorBelow, platformUnder } from '../../stage/terrain.js';
import { isResting } from './hop.js';

// as far as a hop carries him, and as near as it comes down to a hero
const REACH = 52;
const OFF_THE_HERO = 18;
// thinking ticks he waits for room up there before he goes all the same
const PATIENCE = 120;
const HAIR = 0.01;

// where they stand, or will once they are down: one who has just hopped rests where he comes down
const upThere = (game, raider, { landingY, road }) =>
  game.fighters
    .filter(
      (one) =>
        one !== raider &&
        one.side === 'enemy' &&
        one.state !== 'ko' &&
        !one.posted &&
        (isResting(one) || Math.abs(one.y - landingY) <= STEP_UP),
    )
    .map((one) => ({
      x: one.airborne ? (one.ai.landsAt ?? one.x) : one.x,
      room: gapOfFriends(one, raider, road),
    }));

// where nobody comes down on another's head: the spot he wants, or the nearest free one beside those who stand there;
// null while there is none
function nearestFree(men, { toX, side, landingY }, { game, raider }) {
  const hero = heroNear(game, raider.x);
  const isFree = (spot) => men.every(({ x, room }) => Math.abs(x - spot) >= room);
  const isGround = (spot) =>
    Math.abs(floorBelow(game.terrain, spot, landingY - STEP_UP) - landingY) <= STEP_UP;
  const beyond = men.map(({ x, room }) => x + side * (room + HAIR));

  const spots = [toX, ...beyond].filter(
    (spot) =>
      (spot - toX) * side >= 0 &&
      Math.abs(spot - raider.x) <= REACH &&
      (spot === toX || (hero.x - spot) * side >= OFF_THE_HERO) &&
      isGround(spot) &&
      isFree(spot),
  );

  return spots.sort((one, other) => Math.abs(one - toX) - Math.abs(other - toX))[0] ?? null;
}

const LEVEL_WITH = 8;

// a cart is too narrow to come down beside anybody, whoever's turn it is
const isOntoCart = ({ terrain }, { y }, toX) =>
  Boolean(platformUnder(terrain, toX, floorBelow(terrain, toX, y - LEVEL_WITH))?.raiders);

// one who leaps from deck to deck waits until nobody stands where he would come down, but for one whose turn it is
export function isLandingTaken(game, raider, toX) {
  const road = missionOf(game);
  if (!road.raidersApart || (raider.hasToken && !isOntoCart(game, raider, toX))) {
    return false;
  }

  return upThere(game, raider, { landingY: raider.y + LEVEL_WITH, road }).some(
    ({ x, room }) => Math.abs(x - toX) < room,
  );
}

// where he comes down from a hop on a road whose raiders keep apart (`raidersApart` on its mission); on any other,
// where the hop was planned
export function landingSpot(game, raider, { toX, rise }) {
  const road = missionOf(game);
  if (!road.raidersApart || raider.ai.waited > PATIENCE) {
    return toX;
  }

  const landingY = raider.y - rise;
  const side = Math.sign(toX - raider.x) || raider.facing;

  const men = upThere(game, raider, { landingY, road });

  return nearestFree(men, { toX, side, landingY }, { game, raider });
}

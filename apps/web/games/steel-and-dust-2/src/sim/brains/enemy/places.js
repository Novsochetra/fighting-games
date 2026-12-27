import { heroNear } from '../../coop/heroes.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';
import { gapOfFriends } from '../../fighters/separate.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { missionOf } from '../../stage/mission.js';
import { STEP_UP, floorBelow, isWall } from '../../stage/terrain.js';

const gapTo = (hero, { x }) => Math.abs(x - hero.x);

const isOnHisWay = ({ state, ai }) => state === 'walk' && !ai.isHeld && ai.place !== undefined;

// where one on his way is headed; whoever stands, or can go no further on his cart, is counted where he stands
const placeOf = (hero, raider) => (isOnHisWay(raider) ? raider.ai.place : gapTo(hero, raider));

const SIDE_BY_SIDE = 16;

// one with his turn to strike, then whoever is nearer, or one would have to come through the others to his place. Of
// two side by side it is whoever came first: they would change places for ever
function comesBefore(game, hero, [one, raider]) {
  if (one.hasToken !== raider.hasToken) {
    return one.hasToken;
  }

  const lead = gapTo(hero, raider) - gapTo(hero, one);
  if (Math.abs(lead) > SIDE_BY_SIDE) {
    return lead > 0;
  }

  return game.fighters.indexOf(one) < game.fighters.indexOf(raider);
}

function beforeHim(game, raider, hero) {
  const side = Math.sign(raider.x - hero.x);

  return game.fighters.filter(
    (one) =>
      one !== raider &&
      one.side === 'enemy' &&
      one.state !== 'ko' &&
      !one.posted &&
      Math.sign(one.x - hero.x) === side &&
      onOneLevel(game.terrain, one, raider) &&
      comesBefore(game, hero, [one, raider]),
  );
}

const LOOKS_BACK = 100;
const STRIDE = 4;

// how far he can back off: to the foot of a wall, the lip of a drop or the screen's edge
function roomBehind(game, raider, side) {
  const { terrain } = game;
  const { min, max } = arenaBounds(game, raider);
  let feetY = raider.y;
  let room = 0;
  while (room < LOOKS_BACK) {
    const x = raider.x + side * (room + STRIDE);
    const floor = floorBelow(terrain, x, feetY);
    if (x < min || x > max || isWall(terrain, x, feetY) || floor - feetY > STEP_UP) {
      break;
    }

    feetY = floor;
    room += STRIDE;
  }

  return room;
}

// clear of the others by a hair, and by two before a man: of two places as near he takes the one behind that man, or
// each would push the other on at the hero
const HAIR = 0.01;

// where nobody leaves him room, as on a short ledge, he stands as far from them as he can
function farthestFrom(spots, wanted, { least, most }) {
  const clearOf = (place) => Math.min(...spots.map(({ at }) => Math.abs(place - at)));

  return [wanted, least, Math.max(least, most)].sort(
    (one, other) => clearOf(other) - clearOf(one),
  )[0];
}

function nearestFree(spots, wanted, reach) {
  const { least, most } = reach;
  const isFree = (place) =>
    place >= least && place <= most && spots.every(({ at, room }) => Math.abs(place - at) >= room);
  const beside = spots.flatMap(({ at, room }) => [at - room - 2 * HAIR, at + room + HAIR]);
  const [best = farthestFrom(spots, wanted, reach)] = [wanted, ...beside]
    .filter(isFree)
    .sort((one, other) => Math.abs(one - wanted) - Math.abs(other - wanted));

  return best;
}

// on a road whose raiders keep apart (`raidersApart` on its mission) each looks for a place of his own on his side of
// the hero: the nearest to the gap he wants where nobody who comes before him stands or is headed
export function freePlace(game, raider, { wanted, least }) {
  const road = missionOf(game);
  if (!road.raidersApart) {
    return wanted;
  }

  const hero = heroNear(game, raider.x);
  const spots = beforeHim(game, raider, hero).map((one) => ({
    at: placeOf(hero, one),
    room: gapOfFriends(one, raider, road),
  }));
  const most = gapTo(hero, raider) + roomBehind(game, raider, Math.sign(raider.x - hero.x) || 1);
  raider.ai.place = nearestFree(spots, Math.max(least, Math.min(wanted, most)), { least, most });

  return raider.ai.place;
}

const NEIGHBOURS = 40;

// two who wait, each of whom means to stand where the other is: they would have to walk through one another
const isCrossed = (game, hero, [one, other]) =>
  !other.hasToken &&
  other !== one &&
  other.side === 'enemy' &&
  other.ai.place !== undefined &&
  Math.sign(one.x - hero.x) === Math.sign(other.x - hero.x) &&
  Math.abs(one.x - other.x) < NEIGHBOURS &&
  (gapTo(hero, one) - gapTo(hero, other)) * (one.ai.spacing - other.ai.spacing) < 0 &&
  onOneLevel(game.terrain, one, other);

// they trade the distance they wait at, and each stays on his side
export function tradePlaces(game, raider) {
  const hero = heroNear(game, raider.x);
  const other = game.fighters.find((one) => isCrossed(game, hero, [raider, one]));
  if (other && missionOf(game).raidersApart) {
    const { spacing } = raider.ai;
    raider.ai.spacing = other.ai.spacing;
    other.ai.spacing = spacing;
  }
}

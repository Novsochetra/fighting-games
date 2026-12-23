import { VIEW_WIDTH } from '../../config.js';
import { FENCE } from '../../data/lake-hazards.js';
import { HURDLE } from '../../data/thorn-fences.js';
import { heroesOf, inFight } from '../coop/heroes.js';
import { addDust } from '../fx/particles.js';
import { missionOf } from '../stage/mission.js';
import { STEP_UP, floorBelow, platformUnder, waterAt } from '../stage/terrain.js';
import { createFences, isBroken } from './fences.js';
import { sharesFloor } from './hurdle-hold.js';
import { throwCanes } from './thorn-canes.js';

// as near it as anyone stands
const BESIDE = FENCE.halfWidth + 1;

const within = (x, { left, right }, margin) => x > left - margin && x < right + margin;

function isInTheWay(game, x) {
  const { wayIn, wayOut, zones } = missionOf(game);
  const doors = [wayIn, wayOut?.doorway].filter(Boolean);
  const lifts = zones
    .filter(({ exit }) => exit)
    .map(({ exit }) => ({ left: exit.x, right: exit.x + exit.width }));

  return [...doors, ...lifts].some((way) => within(x, way, HURDLE.clearOfDoor));
}

function hasRoom(game, x) {
  const standing = game.fences.filter((fence) => !isBroken(fence));
  const nearest = Math.min(...standing.map((fence) => Math.abs(fence.x - x)));
  const hurdles = standing.filter(
    (fence) => fence.hurdle && Math.abs(fence.x - x) < VIEW_WIDTH,
  ).length;

  return nearest >= HURDLE.clearOfFence && hurdles < HURDLE.most;
}

// where he held it, or drawn back to him from a hero who stands there: set down on one, it would
// throw him aside, into the water by a breach. Null where the two of them leave no room for it
function spotBefore(game, bearer) {
  const { facing, x, y } = bearer;
  const held = x + facing * HURDLE.ahead;
  const floor = floorBelow(game.terrain, x, y);
  const heroes = heroesOf(game).filter(
    (hero) => inFight(hero) && sharesFloor(game, { x, y: floor }, hero),
  );

  const room = heroes
    .filter((hero) => Math.abs(hero.x - held) < BESIDE)
    .map((hero) => facing * (hero.x - x) - BESIDE);
  const ahead = Math.min(HURDLE.ahead, ...room);
  const spot = x + facing * ahead;
  const isOnOne = heroes.some((hero) => Math.abs(hero.x - spot) < FENCE.halfWidth);

  return ahead < 0 || isOnOne ? null : spot;
}

const isFirm = (terrain, x, y) => !waterAt(terrain, x) && !platformUnder(terrain, x, y)?.afloat;

// firm ground as high as his own, and as far as it holds anyone off, so nobody is set down beside it
// in the water, in a wall or on planks that may drop
function footingAt({ terrain }, bearer, x) {
  const floor = floorBelow(terrain, bearer.x, bearer.y);
  const y = floorBelow(terrain, x, floor - STEP_UP);
  const isLevel = (at) => {
    const row = floorBelow(terrain, at, y - STEP_UP);

    return Math.abs(row - y) <= STEP_UP && isFirm(terrain, at, row);
  };

  return Math.abs(y - floor) <= STEP_UP && [x - BESIDE, x, x + BESIDE].every(isLevel) ? y : null;
}

// where a Thorn Bearer falls his hurdle stays standing, half the fence it was; where it cannot, it
// goes down with him in a burst of canes
export function leaveHurdle(game, bearer) {
  if (!bearer.def.hurdle) {
    return;
  }

  const { facing } = bearer;
  const x = spotBefore(game, bearer);
  const y = x === null ? null : footingAt(game, bearer, x);
  game.io.sfx('hurdleDown', false, { x: bearer.x });
  if (y === null || isInTheWay(game, x) || !hasRoom(game, x)) {
    throwCanes(game, { x: bearer.x + facing * HURDLE.ahead, y: bearer.y, count: 12, height: 34 });
    return;
  }

  const [fence] = createFences([{ x, y }]);
  game.fences.push({ ...fence, hits: FENCE.hits - HURDLE.blows, hurdle: true, facing });
  addDust(game, { x, y, count: 5 });
}

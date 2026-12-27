import { clamp } from '../../../../src/lib/math.js';
import { createLakeRaid } from '../../../../src/sim/hazards/lake-raid.js';
import { isConvoy, sail } from '../../../../src/sim/hazards/boat-motion.js';
import { waterAt } from '../../../../src/sim/stage/terrain.js';

const boatLaidBy = ({ boats }, spec) =>
  boats.find(({ convoy, phase }) => convoy === spec.convoy && phase === spec.phase);

// what stands on a deck is laid out where the deck sets off, and by now that lies wherever the last seek took it
export function stowOnDecks(game, mission) {
  const stowed = game.breakables.filter(({ aboard }) => aboard);
  for (const from of stowed.length ? mission.boats : []) {
    const way = boatLaidBy(game, from).x - from.x;
    for (const thing of stowed.filter(({ x }) => x >= from.x && x <= from.x + from.width)) {
      thing.x += way;
    }
  }
}

// a raiders' boat, or what is left of it, stays behind with the raiders
function clearRaiderBoats(game) {
  const { platforms } = game.terrain;
  for (const boat of game.boats.filter((one) => !isConvoy(one) && platforms.includes(one))) {
    platforms.splice(platforms.indexOf(boat), 1);
  }

  game.boats = game.boats.filter(isConvoy);
}

// as if it had carried him to `x` from its near bank with all that stands on it, its calls on the way behind it
function placeDeck(game, boat, { from: { x: start, mooring, width, wallow }, x }) {
  const at = clamp(Math.round(x - width / 2), start, mooring);
  const [hasLeft, hasLanded] = [at > start, at === mooring];

  sail(game, boat, at - boat.x);
  Object.assign(boat, { x: at, way: at - start, due: 0, steps: undefined, calledAt: undefined });
  Object.assign(boat, { sailing: hasLeft, moving: hasLeft && !hasLanded, hasLeft, hasLanded });
  boat.hasDrunk = Boolean(wallow) && x >= wallow.to;
}

// raised only now, a dust devil he has passed would stand in a view it never crosses on a real ride
const devilsBehind = (mission, x) =>
  mission.zones
    .flatMap(({ dustDevils = [] }) => dustDevils.map(({ at }) => at))
    .filter((at) => at < x);

// a lake crossed on one deck has it wherever the hero is set down: at the near bank before he has come to
// it, under him on the way over, and at the far one behind him
export function placeDecks(game, mission, x) {
  if (!mission.boats?.length) {
    return;
  }

  clearRaiderBoats(game);
  game.lakeRaid = { ...createLakeRaid(), raised: devilsBehind(mission, x) };

  for (const from of mission.boats) {
    if (waterAt(game.terrain, from.x)?.footing !== undefined) {
      placeDeck(game, boatLaidBy(game, from), { from, x });
    }
  }
}

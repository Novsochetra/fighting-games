import { LYING_REACH, USUAL_REACH } from '../../data/enemies/raider-reach.js';
import { STEP_UP, floorBelow, isWall, waterAt } from '../stage/terrain.js';

// how far off his spot he may roll, and how much of that a place costs that is a step down or not quite level
const ROLLS = 56;
const COSTS = { below: 6, dropShare: 0.25, uneven: 16, taken: 34 };
// no more than this between the floor under one end of him and under the other is level
const LEVEL = 2;
const COLUMNS = 3;
const BODY_ON_BODY = 16;

function endsOf({ facing, def }) {
  const [back, front] = LYING_REACH[def?.sprite] ?? USUAL_REACH;

  return facing > 0 ? { left: back, right: front } : { left: front, right: back };
}

// how far the floor under him rises or falls from `y`, at the worst column of him
function worstUnder(terrain, { x, y }, { left, right }) {
  let worst = 0;
  for (let at = -left; at < right + COLUMNS && worst <= STEP_UP; at += COLUMNS) {
    const column = x + Math.min(at, right);
    worst = Math.max(worst, Math.abs(floorBelow(terrain, column, y - STEP_UP) - y));
  }

  return worst;
}

const liesThere =
  (body, { x, y }) =>
  (one) =>
    one !== body &&
    one.side === body.side &&
    (one.state === 'ko' || one.state === 'down') &&
    !one.airborne &&
    one.stateTime > body.stateTime &&
    Math.abs(one.y - y) <= STEP_UP &&
    Math.abs(one.x - x) < BODY_ON_BODY;

const dropCost = (drop) => (drop > STEP_UP ? COSTS.below + drop * COSTS.dropShare : 0);

// what it costs to lie at a spot, or Infinity where the floor does not hold all of him
function costOf(game, body, { spot, ends }) {
  const worst = worstUnder(game.terrain, spot, ends);
  if (worst > STEP_UP) {
    return Infinity;
  }

  return (
    Math.abs(spot.x - body.x) +
    dropCost(spot.y - body.y) +
    (worst > LEVEL ? COSTS.uneven : 0) +
    (game.fighters.some(liesThere(body, spot)) ? COSTS.taken : 0)
  );
}

const isOpen = (terrain, x, floor) => floor >= (waterAt(terrain, x)?.level ?? Infinity);

// the spots he can roll to on one side, each with its floor: as far as a wall or open water
function spotsToward(terrain, body, side) {
  const spots = [];
  let feetY = body.y;
  for (let step = 1; step <= ROLLS; step++) {
    const x = body.x + side * step;
    const floor = floorBelow(terrain, x, feetY - STEP_UP);
    if (isWall(terrain, x, feetY) || isOpen(terrain, x, floor)) {
      break;
    }

    spots.push({ x, y: floor });
    feetY = floor;
  }

  return spots;
}

// where the floor holds all of a body but `overhang` px at either end, the nearest such place to him that nobody lies
// on already, or null
export function roomFor(game, body, overhang) {
  const { terrain } = game;
  const { left, right } = endsOf(body);
  const ends = { left: left - overhang, right: right - overhang };
  const here = { x: body.x, y: floorBelow(terrain, body.x, body.y - STEP_UP) };
  if (costOf(game, body, { spot: here, ends }) === 0) {
    return here;
  }

  let [best, least] = [null, Infinity];
  for (const spot of [here, ...spotsToward(terrain, body, -1), ...spotsToward(terrain, body, 1)]) {
    const cost = costOf(game, body, { spot, ends });
    if (cost < least) {
      [best, least] = [spot, cost];
    }
  }

  return best;
}

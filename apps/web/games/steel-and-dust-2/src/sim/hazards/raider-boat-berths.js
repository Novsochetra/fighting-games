import { BOAT, BOAT_KINDS } from '../../data/boats.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { waterAt } from '../stage/terrain.js';

// one that keeps `apart` lies clear of the deck, and the next one clear of its stern or its team
function endToEnd({ kind, target, side, width, berth }) {
  const { apart, leads = 0 } = BOAT_KINDS[kind];
  const next = berth * (width + leads + apart.next);

  return side < 0
    ? target.x - apart.behind - width - next
    : target.x + target.width + apart.ahead + next;
}

// it comes alongside in its lane half over the deck's end, its raiders stepping down onto it, or
// only its bow over it (`bowOver`), end on, so two hulls never lie over one another; a second boat
// on the same side comes alongside the first, its raiders crossing its deck
export function alongside(boat) {
  const { kind, target, side, width, berth } = boat;
  if (BOAT_KINDS[kind].apart) {
    return endToEnd(boat);
  }

  const out = width * (berth + 1) - (BOAT_KINDS[kind].bowOver ?? width / 2);

  return side < 0 ? target.x - out : target.x + target.width + out - width;
}

// one that comes up from astern starts behind the deck whichever side it makes for
export function offScreenStart(game, { kind, side, width }) {
  const { left, right } = screenEdges(game);
  const fromBehind = side < 0 || BOAT_KINDS[kind].astern;

  return fromBehind ? left - width - BOAT.offScreen : right + BOAT.offScreen;
}

export function lakeUnder(game, x) {
  const water = waterAt(game.terrain, x);

  return water?.lake ? water : null;
}

export function overLake(game, x, width) {
  const lake = lakeUnder(game, x);

  return lake !== null && x + width <= lake.to;
}

function reachOf(game, { target, width }) {
  const lake = lakeUnder(game, target.x);

  return { least: lake.from, most: lake.to - width };
}

// a poled boat slips along behind the deck it lies at rather than up onto a landing
export function berthX(game, boat) {
  if (!BOAT_KINDS[boat.kind].poled) {
    return alongside(boat);
  }

  const { least, most } = reachOf(game, boat);

  return Math.min(Math.max(alongside(boat), least), most);
}

// a side is open when the boat both starts and comes alongside over the lake: with a pier still on
// screen behind the convoy, it would race in across the pier's deck
export function openWater(game, boat) {
  return (
    overLake(game, alongside(boat), boat.width) &&
    overLake(game, offScreenStart(game, boat), boat.width)
  );
}

import { heroNear } from '../coop/heroes.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { isBroken } from '../hazards/fences.js';
import { drownedBetween } from '../hazards/flood-shore.js';
import { propArt } from '../hazards/prop-art.js';
import { letsRaidersBy } from '../hazards/stakes-hold.js';
import { isDecked } from './deck-entry.js';
import { missionOf } from './mission.js';
import { bridgeAt, groundAt, waterAt, waterBetween } from './terrain.js';

// a raider walks in from this far outside the screen to this far inside it (arena-bounds.js)
const ENTRY_OUTSIDE = 18;
const ENTRY_INSIDE = 10;
// no wall is narrower than this
const STEP_WIDE = 4;

// how a raider walking in comes over a gap (brains/enemy/leap.js, vault.js): the widest he clears, and how
// near its edge he may start, or he is in it before he is off
const LEAP = { widest: 60, runUp: 2 };
const VAULT = { widest: 108, runUp: 14 };

const wayOver = ({ vaults }) => (vaults ? VAULT : LEAP);

export function entryX(game, side) {
  const { left, right } = screenEdges(game);

  return side < 0 ? left - ENTRY_OUTSIDE : right + ENTRY_OUTSIDE;
}

// ground above the top of the screen, as an end wall's: whoever climbed it would stand unseen
function risesOffScreen(terrain, from, to) {
  for (let x = from; x <= to; x += STEP_WIDE) {
    if (groundAt(terrain, x) < 0) {
      return true;
    }
  }

  return groundAt(terrain, to) < 0;
}

// a raider never walks in over a moat, or, on a road that asks (`noEntryOverWalls`), a wall off the
// screen
export function isBarred(game, side) {
  const x = entryX(game, side);
  const path = ENTRY_OUTSIDE + ENTRY_INSIDE;
  const [from, to] = side < 0 ? [x, x + path] : [x - path, x];

  return (
    waterBetween(game.terrain, from, to) ||
    (drownedBetween(game.terrain, from, to) && !isDecked(game, from, to)) ||
    Boolean(missionOf(game).noEntryOverWalls && risesOffScreen(game.terrain, from, to))
  );
}

// a gap in the road, with no bridge over it that is level with the bank he stands on; on a lake raiders
// come by boat
function isGap(terrain, x, y) {
  const water = waterAt(terrain, x);

  return water !== null && !water.lake && bridgeAt(terrain, x, y) === null;
}

// the edge of the screen, or with a gap there the bank beyond it, past any column that stands in it and
// far enough back to leap
function setOut(game, side, type) {
  const { terrain } = game;
  let x = entryX(game, side);
  const water = waterAt(terrain, x) ?? waterAt(terrain, x - side * wayOver(type).runUp);
  if (!water || water.lake) {
    return { side, x };
  }

  while (waterAt(terrain, x) || waterAt(terrain, x + side * ENTRY_OUTSIDE)) {
    x += side;
  }

  return { side, x: x + side * ENTRY_OUTSIDE };
}

const insideOf = (game, side) => entryX(game, side) - side * (ENTRY_OUTSIDE + ENTRY_INSIDE);

function widestGap(game, { side, x }) {
  const { terrain } = game;
  const inside = insideOf(game, side);
  const y = groundAt(terrain, x);
  let widest = 0;
  let width = 0;
  for (let at = x; side * (at - inside) >= 0 || width > 0; at -= side) {
    width = isGap(terrain, at, y) ? width + 1 : 0;
    widest = Math.max(widest, width);
  }

  return widest;
}

// nobody comes in from beyond a thorn fence that still stands and holds him: he could not get at the hero
function isBehindThorns(game, { x }) {
  const hero = heroNear(game, x).x;
  const isBetween = (fence) => (fence.x - hero) * (fence.x - x) < 0;

  return (
    Boolean(propArt(game, 'fence').thorns) &&
    game.fences.some(
      (fence) => !letsRaidersBy(fence) && !fence.low && !isBroken(fence) && isBetween(fence),
    )
  );
}

const isWayIn = (game, spot, type) =>
  widestGap(game, spot) <= wayOver(type).widest && !isBehindThorns(game, spot);

// where a raider due in from `side` of the screen starts: there, or on the other side when only that is
// a way in, so with water at both edges nobody is made in it. Over water he keeps to its bridge
// (`byBridge`), if one is left
export function entrySpot(game, side, type) {
  const spots = [side, -side].map((one) => setOut(game, one, type));
  const spot = spots.find((one) => isWayIn(game, one, type)) ?? spots[0];
  const path = [spot.x, insideOf(game, spot.side)].sort((first, second) => first - second);

  return { ...spot, byBridge: waterBetween(game.terrain, ...path) };
}

// a road may ask that nobody sets out in its water (`entersDry`); on the others a raider starts at the
// edge of the screen he is due from, whatever is there
export function wayIn(game, side, type) {
  return missionOf(game).entersDry
    ? entrySpot(game, side, type)
    : { side, x: entryX(game, side), byBridge: false };
}

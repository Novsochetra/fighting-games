import { BOAT_KINDS } from '../../data/boats.js';
import { LOOT_MOTION as MOTION } from '../../data/loot.js';
import { clamp } from '../../lib/math.js';
import { weightNow } from '../bosses/gravity-warden/weight.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { currentZone, missionOf } from '../stage/mission.js';
import { floorBelow, isWall, platformUnder } from '../stage/terrain.js';

const EDGE_MARGIN = 4;

// a piece's y is its bottom: it rests with its foot on the floor
function moveSideways(piece, game) {
  const toX = piece.x + piece.vx;
  const { left, right } = screenEdges(game);
  if (toX < left + EDGE_MARGIN || toX > right - EDGE_MARGIN || isWall(game.terrain, toX, piece.y)) {
    piece.vx = -piece.vx * MOTION.bounce;
    return;
  }

  piece.x = toX;
}

// too soft a bounce to leave the floor: the piece rolls on with what is left of its speed
function land(piece, floor) {
  piece.y = floor;
  piece.vx *= MOTION.friction;
  if (Math.abs(piece.vy) < MOTION.settleSpeed) {
    piece.vy = 0;
    piece.rolling = true;
    return false;
  }

  piece.vy = -piece.vy * MOTION.bounce;

  return true;
}

const ROLLS_IN = 0.5;

// a deck may keep what falls on it so far from its ends (`lootIn`): there it would lie half over them; and a zone
// its heroes so far from its edges (`heroMargin`): past them it would lie out of reach
function restsBetween(game, { x, y }) {
  const deck = platformUnder(game.terrain, x, y);
  const least = BOAT_KINDS[deck?.kind]?.lootIn;
  if (least) {
    return [deck.x + least, deck.x + deck.width - least];
  }

  const { left, right } = screenEdges(game);
  const margin = currentZone(game)?.heroMargin;

  return margin ? [left + margin, right - margin] : [x, x];
}

const wayIn = (game, piece) => clamp(piece.x, ...restsBetween(game, piece)) - piece.x;

// a rolling piece slows on the floor and comes to rest; it follows small dips and drops off a ledge
function roll(piece, game) {
  piece.vx *= MOTION.rollFriction;
  if (Math.abs(piece.vx) < MOTION.rollStop) {
    const way = wayIn(game, piece);
    if (way !== 0) {
      piece.x += clamp(way, -ROLLS_IN, ROLLS_IN);
      return;
    }

    Object.assign(piece, { vx: 0, rolling: false, landed: true });
    return;
  }

  moveSideways(piece, game);
  const floor = floorBelow(game.terrain, piece.x, piece.y - 1);
  if (floor - piece.y > MOTION.rollDip) {
    piece.rolling = false;
    return;
  }

  piece.y = floor;
}

// what it lay on has gone from under it: a cart tipped over, a plank fallen; only on a road that asks
// (`lootFalls` on its mission), as on the older ones a coin stays where it lay
function loseFloor(piece, game) {
  if (!missionOf(game).lootFalls) {
    return;
  }

  if (floorBelow(game.terrain, piece.x, piece.y - 1) - piece.y > MOTION.rollDip) {
    Object.assign(piece, { landed: false, rolling: false, vy: 0 });
  }
}

// returns true on the tick a piece strikes the floor hard enough to bounce, for its clink
export function fallAndBounce(piece, game) {
  if (piece.landed) {
    loseFloor(piece, game);
    return false;
  }

  if (piece.rolling) {
    roll(piece, game);
    return false;
  }

  piece.vy += MOTION.gravity * weightNow(game);
  piece.vx *= MOTION.airDrag;
  moveSideways(piece, game);
  const floor = floorBelow(game.terrain, piece.x, piece.y - 1);
  const next = piece.y + piece.vy;
  if (piece.vy > 0 && next >= floor) {
    return land(piece, floor);
  }

  piece.y = next;

  return false;
}

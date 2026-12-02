import { COLORS } from '../../art/colors.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { addFloatText } from '../fx/effects.js';

// the Thief Monkey runs for loot lying this far off at most, snatches a piece this close to its
// hands, carries it on its back as it runs from the hero and gets away with it once it reaches the
// screen's edge; a blow that lands on it makes it drop the piece, which bounces off as if spilled
const LOOKS = 200;
const SNATCH = 8;
const HELD_UP = 11;
const DROP_LIFT = -2.4;
const DROP_SPEED = 0.8;
const ESCAPE = 9;
const HOLDS_ON = new Set(['idle', 'walk', 'attack']);

const onTheRoad = (piece) => (piece.landed || piece.rolling) && !piece.carrier && !piece.taken;

// the piece lying nearest the thief, or none worth the run
export function pieceToSteal(game, thief, reach = LOOKS) {
  const { left, right } = screenEdges(game);
  const inReach = game.loot.filter(
    (piece) =>
      onTheRoad(piece) && piece.x > left && piece.x < right && Math.abs(piece.x - thief.x) <= reach,
  );
  const gap = (piece) => Math.abs(piece.x - thief.x);

  return inReach.reduce((best, piece) => (!best || gap(piece) < gap(best) ? piece : best), null);
}

export function snatchLoot(game, thief) {
  const piece = pieceToSteal(game, thief, SNATCH);
  if (!piece) {
    return;
  }

  piece.carrier = thief;
  thief.ai.loot = piece;
  game.io.sfx('clink', false, { x: piece.x, vol: 0.7 });
}

function dropPiece(piece, thief) {
  thief.ai.loot = null;
  Object.assign(piece, {
    carrier: null,
    vx: thief.facing * -DROP_SPEED,
    vy: DROP_LIFT,
    landed: false,
    rolling: false,
  });
}

// a carried piece rides on the thief's back and keeps its time, so it never fades while held
export function carryPiece(piece) {
  const thief = piece.carrier;
  if (thief.removed || !HOLDS_ON.has(thief.state)) {
    dropPiece(piece, thief);
    return;
  }

  Object.assign(piece, { x: thief.x, y: thief.y - HELD_UP });
}

export function isAtTheEdge(game, thief) {
  const { left, right } = screenEdges(game);

  return thief.x <= left + ESCAPE || thief.x >= right - ESCAPE;
}

export function escapeWithLoot(game, thief) {
  const piece = thief.ai.loot;
  game.loot = game.loot.filter((each) => each !== piece);
  thief.ai.loot = null;
  thief.removed = true;
  addFloatText(game, { x: thief.x, y: thief.y - 24, text: 'Stolen!', color: COLORS.coral });
  game.io.sfx('warp', false, { x: thief.x, vol: 0.6 });
}

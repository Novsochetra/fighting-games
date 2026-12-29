import { groundAt } from '../../stage/terrain.js';

export const RING_PIECES = 6;
const TURN = Math.PI * 2;
// the flat path the pieces of his broken ring go round him on, and how fast they turn in each of his moods
const ACROSS = 46;
const DEEP = 9;
const SPEEDS = { calm: 0.024, drawn: 0.075, sign: 0.13, blur: 0.4, down: 0 };
const EASE = 0.07;
const GRAVITY = 0.24;
const BOUNCE = 0.32;
const RESTS = 0.9;
const LIFTS = 0.86;
// half of a piece, which lies on the floor by its edge
const HALF = 7;
// how high his waist is over his feet, in the poses that bring it down
const WAIST = 33;
const WAISTS = { hammer3: 25, twin3: 28, rest0: 21, ko1: 21, ko2: 12, sweep0: 30 };

const makePiece = (_, i) => ({ at: (i * TURN) / RING_PIECES, drop: 0, vy: 0, lies: false });

export const makeRing = () => ({
  ...{ turn: 0, speed: SPEEDS.calm, up: WAIST, spread: 1 },
  pieces: Array.from({ length: RING_PIECES }, makePiece),
});

const waistOf = ([strip, frame]) => WAISTS[`${strip}${frame}`] ?? WAIST;

// where a piece is, and whether it is before him (`depth` over 0) or behind him
export function placeOf({ x, y, duel: { ring } }, { at, drop }) {
  const angle = ring.turn + at;
  const depth = Math.sin(angle);

  return {
    x: x + Math.cos(angle) * ACROSS * ring.spread,
    y: y - ring.up + depth * DEEP * ring.spread + drop,
    depth,
  };
}

function fall(game, boss, piece) {
  if (piece.lies) {
    return;
  }

  piece.vy += GRAVITY;
  piece.drop += piece.vy;
  const { x, y } = placeOf(boss, piece);
  const over = y - (groundAt(game.terrain, x) - HALF);
  if (over < 0) {
    return;
  }

  piece.drop -= over;
  piece.lies = piece.vy < RESTS;
  if (piece.vy > 2) {
    game.io.sfx('wardenPiece', false, { x });
  }

  piece.vy *= -BOUNCE;
}

const rise = (piece) =>
  Object.assign(piece, {
    drop: Math.abs(piece.drop) < 0.5 ? 0 : piece.drop * LIFTS,
    vy: 0,
    lies: false,
  });

// `down` is how many of the pieces have lost their hold: all of them, or in his end one after another
export function turnRing(game, boss, { down = 0 } = {}) {
  const { duel } = boss;
  const { ring, mood } = duel;
  ring.speed += (SPEEDS[mood] - ring.speed) * (mood === 'down' ? 0.3 : EASE);
  ring.turn = (ring.turn + ring.speed) % TURN;
  ring.up += (waistOf(duel.pose) - ring.up) * 0.25;
  ring.spread += (1 - ring.spread) * 0.1;
  ring.pieces.forEach((piece, i) => {
    if (i < down) {
      fall(game, boss, piece);
    } else {
      rise(piece);
    }
  });
}

import { clamp, randomBetween } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { addBurst } from '../../summons/bursts.js';

export const QUARTER_TURNS = 4;
const GRAVITY = 0.17;
const BOUNCE = 0.34;
const RESTS = 0.9;
const TURN_EVERY = 5;

export function throwWreck(duel, { x, y, pieces, force = 1 }) {
  duel.wreck.push(
    ...pieces.map((piece) => ({
      piece,
      x: x + randomBetween(-14, 14) * force,
      y: y + randomBetween(-16, 10) * force,
      vx: randomBetween(-2.6, 2.6) * force,
      vy: -randomBetween(1.6, 4.4) * force,
      turn: piece % QUARTER_TURNS,
      age: 0,
      lies: false,
    })),
  );
}

function land(piece, floor) {
  piece.y = floor;
  piece.lies = piece.vy < RESTS;
  piece.vx *= 0.5;
  piece.vy *= -BOUNCE;
}

export function fallWreck({ wreck, floor, left, right }) {
  for (const piece of wreck.filter(({ lies }) => !lies)) {
    piece.age++;
    piece.vy += GRAVITY;
    piece.x = clamp(piece.x + piece.vx, left + 10, right - 10);
    piece.y += piece.vy;
    if (piece.age % TURN_EVERY === 0) {
      piece.turn = (piece.turn + (piece.vx < 0 ? QUARTER_TURNS - 1 : 1)) % QUARTER_TURNS;
    }

    if (piece.y >= floor && piece.vy > 0) {
      land(piece, floor);
    }
  }
}

export function pop(game, { x, y, shakes = 2 }) {
  addBurst(game, { sprite: 'hiveTitanPop', x, y });
  shake(game, shakes, 8);
  game.io.sfx('hiveTitanPop', false, { x });
}

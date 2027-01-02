import { randomBetween } from '../../../lib/math.js';
import { bodyPoint } from '../../fighters/body-point.js';
import { bits } from './dust.js';
import { floorAt } from './place.js';

const FALLS = 0.3;
const BOUNCE = { back: -0.34, least: 1.2 };
const SLIDES = 0.6;
const LIES_FOR = 150;
// what of a piece is under its middle as it lies
const LOW = { kingPlate: 10, kingMoss: 6 };
// in the last of its time it is there and not there
export const GOES = 30;

// a plate, a pipe or a cushion of moss that comes off him: [ahead, up] on his body, and how it is thrown
export function breakOff(game, boss, { name = 'kingPlate', frame = 0, at, throws = 1.2 }) {
  const [ahead, up] = at;
  boss.duel.loose.push({
    ...{ name, frame, ...bodyPoint(boss, { ahead, up }), time: 0, lies: false },
    ...{ facing: ahead % 2 ? 1 : -1 },
    vx: boss.facing * Math.sign(ahead) * randomBetween(throws * 0.3, throws),
    vy: -randomBetween(throws * 0.6, throws * 1.8),
  });
}

function land(game, piece, floor) {
  piece.y = floor;
  if (Math.abs(piece.vy) < BOUNCE.least) {
    Object.assign(piece, { lies: true, time: 0 });
    return;
  }

  const of = piece.name === 'kingMoss' ? 'planks' : 'chips';
  bits(game, { x: piece.x, y: floor, count: 3, spread: 8, up: 1.6, of });
  Object.assign(piece, { vy: piece.vy * BOUNCE.back, vx: piece.vx * SLIDES });
  game.io.sfx(piece.name === 'kingMoss' ? 'kingMoss' : 'kingPlate', false, { x: piece.x });
}

function fall(game, piece) {
  piece.time++;
  if (piece.lies) {
    return;
  }

  piece.vy += FALLS;
  piece.x += piece.vx;
  piece.y += piece.vy;
  const floor = floorAt(game, piece.x) - LOW[piece.name];
  if (piece.y >= floor && piece.vy > 0) {
    land(game, piece, floor);
  }
}

export function dropLoose(game, { duel }) {
  duel.loose.forEach((piece) => fall(game, piece));
  duel.loose = duel.loose.filter(({ lies, time }) => !lies || time < LIES_FOR);
}

export const isGoing = ({ lies, time }) => lies && time > LIES_FOR - GOES;

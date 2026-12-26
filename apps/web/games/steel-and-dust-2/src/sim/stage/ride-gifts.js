import { LOOT_MOTION as MOTION } from '../../data/loot.js';
import { spawnPiece } from '../items/loot-pieces.js';

// how far out from the deck's end a gift is thrown, how high over the deck, and how fast up
const OUT = 34;
const HIGH = 14;
const UP = 3.4;
const SPREAD = 0.35;
// a piece this far inside the deck's end is loot like any other
const INSIDE = 6;
const SIDES = { left: -1, right: 1 };

function ticksToLand(up) {
  const { gravity } = MOTION;

  return (up + Math.sqrt(up * up + 2 * gravity * HIGH)) / gravity;
}

function speedFor(dx, ticks) {
  const { airDrag } = MOTION;

  return (dx * (1 - airDrag)) / (airDrag * (1 - airDrag ** ticks));
}

function toss(game, ride, { from, pieces }) {
  const side = SIDES[from];
  const { x, width } = ride.carrier;
  const start = { x: (side < 0 ? x : x + width) + side * OUT, y: ride.to.floor - HIGH };

  pieces.forEach(([kind, share], i) => {
    const up = UP + i * SPREAD;
    const vx = speedFor(x + width * share - start.x, ticksToLand(up));
    spawnPiece(game, { ...start, kind, vx, vy: -up });
    ride.thrown = [...(ride.thrown ?? []), { piece: game.loot[game.loot.length - 1], side }];
  });
  game.io.sfx('splash', false, { x: start.x, vol: 0.5 });
}

// over the deck's end it flies by itself: loot is kept to the deck and would bounce off its end
function fly({ x, width }, { piece, side }) {
  piece.vy += MOTION.gravity;
  piece.vx *= MOTION.airDrag;
  const flown = { x: piece.x + piece.vx, y: piece.y + piece.vy };
  const inside = side < 0 ? flown.x - x : x + width - flown.x;
  // held as a thief's loot is, so nothing else moves it (items/loot-carry.js)
  piece.carrier = inside < INSIDE ? { state: 'idle', x: flown.x, y: flown.y + 5 } : null;
  Object.assign(piece, flown);

  return inside < INSIDE;
}

// what is thrown aboard along the way (`gifts`: [{ at, from, pieces }], `at` in ticks of the ride,
// each piece a kind of loot and the share of the deck it comes down at)
export function stepGifts(game, ride) {
  if (!ride.gifts) {
    return;
  }

  ride.gifts.filter(({ at }) => at === ride.time).forEach((gift) => toss(game, ride, gift));
  ride.thrown = (ride.thrown ?? []).filter((one) => fly(ride.carrier, one));
}

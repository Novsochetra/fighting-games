import { clamp } from '../../../lib/math.js';
import { groundAt } from '../../stage/terrain.js';
import { inside } from '../duel-acts.js';

export { faceHero } from '../duel-place.js';

// half of him with his gun and his drum, and how far from his middle each of his feet stands
const EDGE = 64;
const FOOT = 38;

// a step he can set a foot on, and how finely the floor is felt for one he cannot
const STEP = 10;
const FEELS = 4;

function openTo(terrain, { from, to }) {
  const way = Math.sign(to - from) * FEELS;
  let x = from;
  while ((to - x) * way > 0) {
    if (Math.abs(groundAt(terrain, x + way) - groundAt(terrain, x)) > STEP) {
      return x - Math.sign(way) * FOOT;
    }

    x += way;
  }

  return to - Math.sign(way) * EDGE;
}

// how far he can go to either side: all of him stays on the screen, and no foot of his in a stair
export const openFloor = (terrain, { left, right, middle }) => ({
  left: openTo(terrain, { from: middle, to: left }),
  right: openTo(terrain, { from: middle, to: right }),
});

export const keepInside = ({ open }, x) => inside(open, x, 0);

// the lowest floor under any of him, so on a step he stands before it, and no part of him over air
export function rowUnder({ terrain }, x, reach = FOOT) {
  const rows = [-1, -0.5, 0, 0.5, 1].map((share) => groundAt(terrain, x + share * reach));

  return Math.max(...rows);
}

// a step of the floor takes him a moment
export function standOnFloor(game, boss, reach) {
  boss.y += clamp(rowUnder(game, boss.x, reach) - boss.y, -2, 2);
}

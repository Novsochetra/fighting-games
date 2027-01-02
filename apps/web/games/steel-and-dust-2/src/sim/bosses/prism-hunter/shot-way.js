import { SHOT_AT } from '../../../data/enemies/prism-hunter-places.js';
import { clamp } from '../../../lib/math.js';
import { inside } from './duel.js';
import { legsThrough, mouthOf } from './light.js';

const EDGE = 14;
const LANDS_PAST = 14;
const LEAVES_PAST = 30;

const isLow = ({ low }, i) => low.includes(i);

function wayFor(spots, heroX) {
  return spots
    .flatMap(({ way, xs }) => way.low.map((i) => ({ way, xs, gap: heroX - xs[i] })))
    .reduce((best, one) => (Math.abs(one.gap) < Math.abs(best.gap) ? one : best));
}

function endOf(boss, last, isOnFloor) {
  const { x, y } = last;
  const { facing, duel } = boss;

  return isOnFloor
    ? { x: x + facing * LANDS_PAST, y: boss.y }
    : { x: facing > 0 ? duel.right + LEAVES_PAST : duel.left - LEAVES_PAST, y: y - LEAVES_PAST };
}

// from his lance over three mirrors, by turns low and high: between two low ones it runs over a hero's head
export function shotWay(boss, heroX) {
  const mouth = mouthOf(boss);
  const { duel, facing } = boss;
  const far = facing > 0 ? duel.right - EDGE : duel.left + EDGE;
  const spots = SHOT_AT.ways.map((way) => ({
    way,
    xs: way.shares.map((share) => mouth.x + (far - mouth.x) * share),
  }));
  const { way, xs, gap } = wayFor(spots, heroX);
  const shift = clamp(gap, -SHOT_AT.shifts, SHOT_AT.shifts);

  const mirrors = xs.map((x, i) => ({
    x: inside(duel, x + shift, EDGE),
    y: boss.y - (isLow(way, i) ? SHOT_AT.low : SHOT_AT.high),
    isLow: isLow(way, i),
  }));
  const end = endOf(boss, mirrors[2], mirrors[2].isLow);

  return { mirrors, legs: legsThrough([mouth, ...mirrors, end]) };
}

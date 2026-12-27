import { clamp, smoothstep } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { comeToGround, takeRow } from '../../fighters/hover.js';
import { groundAt } from '../../stage/terrain.js';
import { hasPerches, middleOf, perchesOf } from './places.js';
import { OUTSIDE, OUT_OF_SIGHT, roomToFly } from './room.js';

// how near the screen's edge he flies
const EDGE = 46;
// how far from the hero he throws from
const APART = 128;

const farther = (first, second, x) =>
  Math.abs(second.x - x) > Math.abs(first.x - x) ? second : first;

const over = (game, x, rise) => ({ x, y: groundAt(game.terrain, x) - rise });

const farEnd = (game, boss, by) => {
  const { min, max } = roomToFly(game, by);

  return heroNear(game, boss.x).x > (min + max) / 2 ? min : max;
};

// he rests at the high perch the hero is not under, or the low one a hero can jump to
function perch(game, boss, high) {
  const spots = perchesOf(game).filter((spot) => Boolean(spot.high) === high);
  const { x } = heroNear(game, boss.x);

  return spots.length ? spots.reduce((best, spot) => farther(best, spot, x)) : null;
}

const nearestPerch = (game, boss) =>
  perchesOf(game)
    .filter(({ high }) => high)
    .sort((one, other) => Math.abs(one.x - boss.x) - Math.abs(other.x - boss.x))[0];

const lifted = ({ x, y }, by) => ({ x, y: y - by });

const apart = (game, boss) => {
  const { min, max } = roomToFly(game, EDGE);
  const { x } = heroNear(game, boss.x);
  const side = boss.x > x ? 1 : -1;
  const there = x + side * APART;
  const fits = there > min && there < max;

  return clamp(fits ? there : x - side * APART, min, max);
};

const nearEnd = ({ min, max }, { x }) => (x < (min + max) / 2 ? min : max);

const pastEdge = (game, { x }) => {
  const { left, right } = screenEdges(game);

  return x < (left + right) / 2 ? left - OUTSIDE : right + OUTSIDE;
};

// the places a leg of a move may end at (`to`), its `rise` over the ground there and
// how far `inside` the screen's edge
const PLACES = {
  here: (game, boss, { rise }) => over(game, boss.x, rise),
  end: (game, boss, { rise, inside = EDGE }) => over(game, farEnd(game, boss, inside), rise),
  apart: (game, boss, { rise }) => over(game, apart(game, boss), rise),
  middle: (game, _boss, { rise }) => over(game, middleOf(game).x, rise),
  sky: (_game, boss) => ({ x: boss.x, y: OUT_OF_SIGHT }),
  high: (game, boss, { rise }) => perch(game, boss, true) ?? over(game, boss.x, rise),
  near: (game, boss, { above = 0 }) => lifted(nearestPerch(game, boss), above),
  low: (game, boss, { rise }) => perch(game, boss, false) ?? over(game, boss.x, rise),
  outside: (game, boss, { rise }) => over(game, pastEdge(game, boss), rise),
  inside: (game, boss, { rise }) => over(game, nearEnd(roomToFly(game, EDGE), boss), rise),
};

export const legAt = (move, time) =>
  move.legs?.find(({ from, until }) => time >= from && time < until) ?? null;

function setOut(game, boss, leg) {
  const to = PLACES[leg.to](game, boss, leg);
  boss.ai.leg = { from: { x: boss.x, y: boss.y }, to };
  // with no stone under him he rests on the wing (flier-frames.js)
  boss.ai.hangs = !hasPerches(game);
  if (leg.faces === 'way' && to.x !== boss.x) {
    boss.facing = Math.sign(to.x - boss.x);
  } else {
    boss.facing = heroNear(game, boss.x).x >= boss.x ? 1 : -1;
  }
}

// a leg of a move carries him from where he is to its place, easing in and out; one that `springs`
// starts slowly and ends at full speed
export function flyLeg(game, boss, move, time) {
  const leg = legAt(move, time);
  if (time === leg.from) {
    setOut(game, boss, leg);
  }

  const { from, to } = boss.ai.leg;
  const share = (time + 1 - leg.from) / (leg.until - leg.from);
  const eased = leg.springs ? share * share : smoothstep(share);
  boss.x = from.x + (to.x - from.x) * eased;
  boss.vx = 0;
  takeRow(boss, from.y + (to.y - from.y) * eased);
}

export function setDown(game, boss) {
  comeToGround(boss);
  Object.assign(boss, { y: groundAt(game.terrain, boss.x), vx: 0, vy: 0, airborne: false });
}

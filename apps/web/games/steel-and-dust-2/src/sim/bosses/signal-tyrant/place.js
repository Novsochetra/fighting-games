import { clamp } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { floorBelow } from '../../stage/terrain.js';
import { inside } from './duel.js';

// half of him with his cannon out, and how near the screen's edge the middle of him comes
const EDGE = 58;
// a gap in the upper floor no wider than this is nothing to him, nor to the light he sends along it
const SPANS = 11;
const TURNS_PAST = 16;
const DROPS = 20;

export const keepInside = (duel, x) => inside(duel, x, EDGE);

const highest = ({ terrain }, x) => floorBelow(terrain, x, -Infinity);

// the row of the upper floor at a place, the slab and the old paving over the dig too
export function rowAt(game, x) {
  const row = highest(game, x);
  const before = highest(game, x - SPANS);
  const after = highest(game, x + SPANS);
  const beside = Math.max(before, after);

  return row - beside > DROPS ? beside : row;
}

export const isInDig = ({ dig }, { x, y }) => x > dig.from && x < dig.to && y > dig.under;

export function glideTo(boss, { x = boss.x, y = boss.y }, { share = 0.1, most = 3 } = {}) {
  boss.x += clamp((x - boss.x) * share, -most, most);
  boss.y += clamp((y - boss.y) * share, -most, most);
}

// his feet are on the floor wherever he goes, and a step of it takes him a moment
export function standOnFloor(game, boss) {
  const row = rowAt(game, boss.x);
  boss.y += clamp(row - boss.y, -2, 3);
}

export function faceHero(game, boss) {
  const gap = heroNear(game, boss.x).x - boss.x;
  if (Math.abs(gap) > TURNS_PAST) {
    boss.facing = Math.sign(gap);
  }
}

// which side of the hero he strikes from: the one he is on, unless the screen's edge leaves no room there
export function sideOf({ duel, x }, heroX, reach) {
  const side = x < heroX ? -1 : 1;
  const spot = heroX + side * reach;

  return Math.abs(spot - keepInside(duel, spot)) < 12 ? side : -side;
}

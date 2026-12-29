import { clamp } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { groundAt } from '../../stage/terrain.js';
import { inside } from './duel.js';

// half of him with his arms hanging, and how near the screen's edge the middle of him comes
const HALF = 44;
const EDGE = 44;
const COLUMN = 8;
const TURNS_PAST = 14;

export const keepInside = (duel, x) => inside(duel, x, EDGE);

// the highest floor under any of him: his hammers hang clear of it wherever he floats
export function clearRow({ terrain }, x) {
  let row = groundAt(terrain, x);
  for (let aside = -HALF; aside <= HALF; aside += COLUMN) {
    row = Math.min(row, groundAt(terrain, x + aside));
  }

  return row;
}

const isLevel = ({ terrain }, x) =>
  groundAt(terrain, x - HALF) === groundAt(terrain, x) &&
  groundAt(terrain, x + HALF) === groundAt(terrain, x);

// the nearest place where the floor is one level under all of him, to lie down on
export function levelSpot(game, duel, x) {
  const from = keepInside(duel, x);
  for (let aside = 0; aside <= HALF * 2; aside += 2) {
    const spot = [from - aside, from + aside].find(
      (each) => each === keepInside(duel, each) && isLevel(game, each),
    );
    if (spot !== undefined) {
      return spot;
    }
  }

  return from;
}

export function glideTo(boss, { x = boss.x, y = boss.y }, { share = 0.1, most = 3 } = {}) {
  boss.x += clamp((x - boss.x) * share, -most, most);
  boss.y += clamp((y - boss.y) * share, -most, most);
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

  return spot === keepInside(duel, spot) ? side : -side;
}

// he slides along with the hero, so the mark on the floor is where his blow would come down now; `lift` holds
// him that much over the row he strikes from
export function aimAt(game, boss, act, { ahead, lift = 0, most = 3.4 }) {
  const hero = heroNear(game, boss.x);
  act.side ??= sideOf(boss, hero.x, ahead);
  boss.facing = -act.side;
  const x = keepInside(boss.duel, hero.x + act.side * ahead);
  const spot = boss.x + boss.facing * ahead;
  glideTo(boss, { x, y: groundAt(game.terrain, spot) - lift }, { share: 0.2, most });
  act.x = boss.x + boss.facing * ahead;
  act.floor = groundAt(game.terrain, act.x);
}

const SINKS = { share: 0.24, most: 5 };

export function sinkDown(game, boss, act) {
  act.x ??= levelSpot(game, boss.duel, boss.x);
  glideTo(boss, { x: act.x, y: groundAt(game.terrain, act.x) }, SINKS);
}

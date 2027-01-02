import { heroNear } from '../coop/heroes.js';

const TURNS_PAST = 16;
const ROOM = 12;

export function faceHero(game, boss) {
  const gap = heroNear(game, boss.x).x - boss.x;
  if (Math.abs(gap) > TURNS_PAST) {
    boss.facing = Math.sign(gap);
  }
}

// he strikes from the side of the hero he is on, unless the screen's edge leaves no room there
export function sideWithRoom({ duel, x }, heroX, { reach, keepInside }) {
  const side = x < heroX ? -1 : 1;
  const spot = heroX + side * reach;

  return Math.abs(spot - keepInside(duel, spot)) < ROOM ? side : -side;
}

import { clamp } from '../../../lib/math.js';
import { heroNear, heroesOf, inFight } from '../../coop/heroes.js';
import { floorBelow, groundAt } from '../../stage/terrain.js';
import { inside } from './duel.js';

// how near the screen's edge the middle of him comes
const EDGE = 48;
const TURNS_PAST = 16;
const BREATHES = 26;

export const keepInside = (duel, x) => inside(duel, x, EDGE);
export const atRest = (duel) => ['idle', Math.floor(duel.time / BREATHES) % 2];

// he always stands on the ground itself: the ledges over it are for the heroes
export function standOnFloor(game, boss) {
  boss.y += clamp(groundAt(game.terrain, boss.x) - boss.y, -3, 4);
}

export function faceHero(game, boss) {
  const gap = heroNear(game, boss.x).x - boss.x;
  if (Math.abs(gap) > TURNS_PAST) {
    boss.facing = Math.sign(gap);
  }
}

// the surface under a hero's feet, a ledge or the floor, in the air too
export const footingOf = (game, hero) => floorBelow(game.terrain, hero.x, hero.y - 1);

// with two heroes he leaps on the one he does not look at
export function preyOf(game, boss) {
  const near = heroNear(game, boss.x);

  return heroesOf(game).find((hero) => hero !== near && inFight(hero)) ?? near;
}

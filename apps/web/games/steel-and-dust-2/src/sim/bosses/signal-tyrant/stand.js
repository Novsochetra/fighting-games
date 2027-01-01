import { heroNear } from '../../coop/heroes.js';
import { faceHero, keepInside, standOnFloor } from './place.js';
import { strideTo } from './stride.js';

// between two moves he walks to this far off the hero
const OFF_HERO = 104;
const PACE = 1.15;
const BREATHES = 26;

export const atRest = (duel) => ['idle', Math.floor(duel.time / BREATHES) % 2];

export function playStand(game, boss) {
  const { duel } = boss;
  const hero = heroNear(game, boss.x);
  const side = boss.x < hero.x ? -1 : 1;
  faceHero(game, boss);
  const isWalking = strideTo(game, boss, keepInside(duel, hero.x + side * OFF_HERO), PACE);
  if (!isWalking) {
    standOnFloor(game, boss);
    duel.pose = atRest(duel);
  }
}

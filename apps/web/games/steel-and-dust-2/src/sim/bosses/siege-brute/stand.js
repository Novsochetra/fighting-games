import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { addDust } from '../../fx/particles.js';
import { faceHero, keepInside, standOnFloor } from './place.js';

const OFF_HERO = 112;
const PACE = 1.05;
const NEAR = 3;
const BREATHES = 26;
const STEPS = 4;
// how much of the floor goes by under each picture of his walk
const LONG = 17;

export const atRest = (duel) => ['idle', Math.floor(duel.time / BREATHES) % 2];

function footfall(game, boss) {
  addDust(game, { x: boss.x + boss.facing * 30, y: boss.y, count: 2 });
  shake(game, 1, 5);
  game.io.sfx('siegeStep', false, { x: boss.x });
}

function stride(game, boss, gap) {
  const { duel } = boss;
  const step = Math.sign(gap) * Math.min(PACE, Math.abs(gap));
  const before = Math.floor(duel.gone / LONG);
  boss.x += step;
  duel.gone += step * boss.facing;

  const now = Math.floor(duel.gone / LONG);
  const frame = ((now % STEPS) + STEPS) % STEPS;
  duel.pose = ['walk', frame];
  if (now !== before && frame % 2 === 0) {
    footfall(game, boss);
  }
}

export function playStand(game, boss) {
  const { duel } = boss;
  const hero = heroNear(game, boss.x);
  const side = boss.x < hero.x ? -1 : 1;
  const gap = keepInside(duel, hero.x + side * OFF_HERO) - boss.x;
  faceHero(game, boss);
  standOnFloor(game, boss);
  if (Math.abs(gap) > NEAR) {
    stride(game, boss, gap);
  } else {
    duel.pose = atRest(duel);
  }
}

import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { addDust } from '../../fx/particles.js';
import { atRest, faceHero, keepInside, standOnFloor } from './place.js';

// between two moves he runs to this far off the hero
const OFF_HERO = 104;
const PACE = 1.9;
const STRIDE_LENGTH = 26;
const NEAR = 3;

const strideOf = ({ gone }) => Math.abs(Math.floor(gone / STRIDE_LENGTH)) % 2;

function footfall(game, boss) {
  addDust(game, { x: boss.x + boss.facing * 24, y: boss.y, count: 2 });
  shake(game, 1, 4);
  game.io.sfx('hunterStep', false, { x: boss.x });
}

function runTo(game, boss, x) {
  const { duel } = boss;
  const gap = x - boss.x;
  if (Math.abs(gap) < NEAR) {
    return false;
  }

  const before = strideOf(duel);
  const step = Math.sign(gap) * Math.min(PACE, Math.abs(gap));
  boss.x += step;
  duel.gone += step * boss.facing;
  const now = strideOf(duel);
  duel.pose = ['walk', now];
  if (now !== before && now === 0) {
    footfall(game, boss);
  }

  return true;
}

export function playStand(game, boss) {
  const { duel } = boss;
  const hero = heroNear(game, boss.x);
  const side = boss.x < hero.x ? -1 : 1;
  faceHero(game, boss);
  const isRunning = runTo(game, boss, keepInside(duel, hero.x + side * OFF_HERO));
  standOnFloor(game, boss);
  if (!isRunning) {
    duel.pose = atRest(duel);
  }
}

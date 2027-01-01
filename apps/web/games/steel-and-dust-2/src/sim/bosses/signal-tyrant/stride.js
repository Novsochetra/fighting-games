import { shake } from '../../fx/camera-fx.js';
import { addDust } from '../../fx/particles.js';
import { standOnFloor } from './place.js';

const STEPS = 4;
// how much of the floor goes by under each picture of his walk
const LONG = 22;
const NEAR = 3;

function footfall(game, boss) {
  addDust(game, { x: boss.x + boss.facing * 18, y: boss.y, count: 2 });
  shake(game, 1, 5);
  game.io.sfx('tyrantStep', false, { x: boss.x });
}

export function strideTo(game, boss, x, pace) {
  const { duel } = boss;
  const gap = x - boss.x;
  standOnFloor(game, boss);
  if (Math.abs(gap) < NEAR) {
    return false;
  }

  const step = Math.sign(gap) * Math.min(pace, Math.abs(gap));
  const before = Math.floor(duel.gone / LONG);
  boss.x += step;
  duel.gone += step * boss.facing;
  const now = Math.floor(duel.gone / LONG);
  const frame = ((now % STEPS) + STEPS) % STEPS;
  duel.pose = ['walk', frame];
  if (now !== before && frame % 2 === 0) {
    footfall(game, boss);
  }

  return true;
}

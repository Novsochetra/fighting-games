import { shake } from '../../fx/camera-fx.js';
import { passes } from './duel.js';
import { kickUp, rubble, smoke } from './dust.js';
import { standOnFloor } from './place.js';
import { atRest } from './stand.js';

// he kneels, and his belly stands open till he has cooled down
export function playRest(game, boss, act) {
  const { duel } = boss;
  const { sinks, wakes } = act.beats;
  const isDown = act.age >= sinks && act.age < wakes;
  standOnFloor(game, boss);
  duel.pose = isDown ? ['hot', 0] : atRest(duel);
  if (isDown) {
    smoke(game, boss);
  }

  if (passes(act, sinks)) {
    rubble(game, { x: boss.x, y: boss.y, count: 8, spread: 40, up: 1.6 });
    kickUp(game, boss, 46);
    shake(game, 3, 14);
    game.io.sfx('siegeSlumps', false, { x: boss.x });
  }

  if (passes(act, wakes)) {
    game.io.sfx('siegeWakes', false, { x: boss.x });
  }
}

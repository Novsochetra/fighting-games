import { TUMBLE_GRAVITY } from '../fighters/physics.js';
import { footingAt } from '../stage/terrain.js';
import { ultTargets } from './common.js';

export const roadUnder = (game, { x }) => footingAt(game.terrain, x);

// as much speed up as the pull down the physics adds on this tick, so they hang still
export function keepThemUp(game) {
  for (const target of ultTargets(game)) {
    if (target.state === 'juggle') {
      target.vy = Math.min(target.vy, -TUMBLE_GRAVITY);
    }
  }
}

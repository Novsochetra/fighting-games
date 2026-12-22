import { FLOOD } from '../../../data/flood.js';
import { screenEdges } from '../../fighters/arena-bounds.js';

// how many times his own pace a raider walks in at. On a flooded road he runs while he is well out
// of sight, for the lift at its end waits on every one the hero ran away from; elsewhere he walks
export function paceIn(game, raider) {
  if (!game.terrain.floods) {
    return 1;
  }

  const { left, right } = screenEdges(game);
  const outside = Math.max(left - raider.x, raider.x - right);

  return outside > FLOOD.outrun ? FLOOD.hurry / raider.def.speed : 1;
}

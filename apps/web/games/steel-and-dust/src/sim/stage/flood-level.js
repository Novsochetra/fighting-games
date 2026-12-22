import { GROUND_Y } from '../../config.js';
import { surfaceAt } from '../../data/missions/floods.js';

// a spot's flood level as a rise over the road's 0, the way a spec writes heights; null where the
// zone has no flood
export function floodLevelAt(game, x) {
  const row = game?.terrain?.floods ? surfaceAt(game.terrain, x) : null;

  return row === null ? null : GROUND_Y - row;
}

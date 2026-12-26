import { FLOOD } from '../../data/flood.js';
import { isDeep, surfaceAt } from '../../data/missions/floods.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { missionOf } from '../stage/mission.js';

const STRUCK = new Set(['hurt', 'juggle', 'down', 'ko']);

// a raider walks in along the ground; where that is drowned he swims in, to the first footing
export function swimIn(game, fighter) {
  const { left, right } = screenEdges(game);
  const inside = Math.min(fighter.x - left, right - fighter.x);
  fighter.swims = isDeep(game.terrain, fighter.x, fighter.y) && inside < FLOOD.swimMost;
  if (fighter.swims) {
    fighter.y = surfaceAt(game.terrain, fighter.x) + FLOOD.swimDepth;
  }
}

// held to his swimming depth, one of a road's own crew struck on his way in would hang over the water
// for ever
export function stopStruckSwimmer(game, fighter) {
  const struck = fighter.entering && STRUCK.has(fighter.state) && missionOf(game).crew;
  if (struck && isDeep(game.terrain, fighter.x, fighter.y)) {
    Object.assign(fighter, { entering: false, swims: false });
  }
}

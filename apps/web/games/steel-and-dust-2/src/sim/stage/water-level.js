import { POOL_LEVEL } from '../../data/missions/moats.js';
import { missionOf } from './mission.js';
import { groundAt, waterAt } from './terrain.js';

export function waterLevelAt(game, x) {
  if (waterAt(game.terrain, x)?.pool) {
    return POOL_LEVEL;
  }

  const waded = missionOf(game).shallows?.some(({ from, to }) => x >= from && x < to);

  return waded && groundAt(game.terrain, x) > POOL_LEVEL ? POOL_LEVEL : null;
}

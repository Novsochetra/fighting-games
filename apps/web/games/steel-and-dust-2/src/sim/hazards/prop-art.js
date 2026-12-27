import { LAKE_PROP_SETS } from '../../data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { missionOf } from '../stage/mission.js';

// the picture a road draws its fences or its planks from: what those do there beyond the usual (thorns
// that prick, boards that lie where they land) is written with it
export function propArt(game, role) {
  const names = LAKE_PROP_SETS[missionOf(game).lakeProps ?? 'lake'];

  return LAKE_SPRITES[names[role]];
}

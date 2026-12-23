import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { bridgeOf } from '../../sim/hazards/bridge-planks.js';
import { missionOf } from '../../sim/stage/mission.js';

export const sceneAt = (game, x) =>
  missionOf(game).zones.find(({ left, right }) => x >= left && x <= right)?.scene;

// a road's sheet in the light of the zone a thing stands in, where it has one for it (`scenes`)
export const sceneArt = (game, x, name) => LAKE_SPRITES[name].scenes?.[sceneAt(game, x)] ?? name;

// the sheet a span is drawn from: that of a run as long as the one it is in, where its road's planks
// have it (`runs`), or that of its zone
export function spanArt(game, plank, name) {
  const run = LAKE_SPRITES[name].runs?.[bridgeOf(game.fallingPlanks, plank).length];

  return run ?? sceneArt(game, plank.x, name);
}

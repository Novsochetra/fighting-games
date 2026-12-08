import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { missionOf } from '../../sim/stage/mission.js';

function sceneAt(mission, view, x) {
  const zone = mission.zones.find((each) => x >= each.left && x < each.right);
  const scenes = view.backdrops?.[mission.theme]?.zoneScenes?.byName;

  return zone && scenes ? scenes[zone.scene] : null;
}

// for raiders whose sheets were painted for another light than their zone's
export function zoneEnemyTint(game, view, x, themes = PAINTED_THEMES) {
  const mission = missionOf(game);
  const [name, alpha] = (mission && sceneAt(mission, view, x)?.enemyTint) ?? [];
  const color = name ? themes[mission.theme]?.tints?.[name] : null;

  return color ? { color, alpha } : null;
}

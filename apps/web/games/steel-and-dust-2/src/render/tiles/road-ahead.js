import { missionOf } from '../../sim/stage/mission.js';
import { scenePalette } from '../scene/scene-palette.js';
import { layNearStretches, letGoStretches } from './laid-stretches.js';
import { groundShade } from './stretch-shading.js';
import { roadStretches } from './tile-stretches.js';

// a ride shows the zone it leaves till it is over
const roadFromOf = ({ stage }) => (stage.exit ? 0 : (stage.roadFrom ?? 0));

// after each frame a little of the tiled ground ahead is laid, so walking on to it never holds a
// frame; the road of the mission before is let go
export function layRoadAhead(view, game) {
  const mission = missionOf(game);
  const tiles = view.backdrops[mission.theme]?.tiles ?? null;
  if (view.laidRoad && view.laidRoad !== tiles) {
    letGoStretches(view.laidRoad);
  }

  view.laidRoad = tiles;
  if (tiles) {
    layNearStretches(tiles, game.terrain, {
      stretches: roadStretches(mission, tiles),
      cameraX: Math.round(game.camera.x),
      roadFrom: roadFromOf(game),
      shade: groundShade(scenePalette(mission.theme).ground),
    });
  }
}

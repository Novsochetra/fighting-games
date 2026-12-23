import { drawSceneAir, zonesHaveAir } from './scene-air.js';
import { scenePalette } from './scene-palette.js';

// air that belongs to the road itself, drawn on the world, so it goes with the ground on a ride: what
// runs down its walls or swims before them (the `road` plane), over its tiles and under its lights,
// and what lights the decks and all that stands there but never bleaches who stands before the lamp
// (`behind`), under the fighters
export function drawRoadAir(painter, scene, plane) {
  if (!zonesHaveAir(scene.backdrop, plane)) {
    return;
  }

  const { context } = painter;
  const colors = scenePalette(scene.mission.theme).ambient;
  context.save();
  context.translate(scene.cameraX, 0);
  drawSceneAir(painter, { scene, colors, plane });
  context.restore();
}

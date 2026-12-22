import { drawSceneAir, zonesHaveAir } from './scene-air.js';
import { scenePalette } from './scene-palette.js';

// what runs down the road's own walls or swims before them (air on the `road` plane) lies over its
// tiles and under its lights and fighters; drawn on the world, so it goes with the ground on a ride
export function drawRoadAir(painter, { game, backdrop, mission, cameraX }) {
  if (!zonesHaveAir(backdrop, 'road')) {
    return;
  }

  const { context } = painter;
  const colors = scenePalette(mission.theme).ambient;
  context.save();
  context.translate(cameraX, 0);
  drawSceneAir(painter, { scene: { game, backdrop, mission, cameraX }, colors, plane: 'road' });
  context.restore();
}

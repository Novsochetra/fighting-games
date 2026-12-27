import { drawPlate } from '../scene/plate-picture.js';
import { zonePlate } from '../scene/zone-plates.js';
import { sceneSpan } from '../scene/zone-scenes.js';

// the far plates behind the shaft, the one of the zone left fading into the one of the zone ahead:
// the ride's own (`plates`), or else the two zones' own plates where their cameras left them
export function drawPlates(painter, { art, progress, scene, ride }) {
  const { context } = painter;
  const [from, to] = art?.shaft.plates ?? [];
  if (from || to) {
    const span = { from: 0 };
    drawPlate(context, from && { ...from, parallax: 0 }, { span, cameraX: 0 });
    drawPlate(context, to && { ...to, parallax: 0 }, { span, cameraX: 0, alpha: progress });

    return;
  }

  const { mission, backdrop, game } = scene;
  const index = game.stage.zoneIndex;
  const zoneScenes = backdrop.zoneScenes;
  const left = { span: sceneSpan(mission, index), cameraX: ride.from.cameraX };
  const ahead = { span: sceneSpan(mission, index + 1), cameraX: ride.to.cameraX, alpha: progress };
  drawPlate(context, zonePlate(zoneScenes, mission.zones[index]), left);
  drawPlate(context, zonePlate(zoneScenes, mission.zones[index + 1]), ahead);
}

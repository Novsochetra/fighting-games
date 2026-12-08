import { drawAmbient } from '../scene/ambient/index.js';
import { scenePalette } from '../scene/scene-palette.js';

// an effect of the ride's own air plays over the whole ride, or only over `during` ([from, to],
// shares of the ride): leaves that start to stream past halfway, a flash near the top
export const airDuring = (effects, progress) =>
  effects.filter(({ during }) => !during || (progress >= during[0] && progress < during[1]));

export function drawRideAir(painter, { scene, art, progress = 0 }) {
  if (!art?.ambient) {
    return;
  }

  const colors = scenePalette(scene.theme).ambient;
  const sprites = scene.backdrop.zoneScenes?.fx ?? null;
  const effects = airDuring(art.ambient, progress);
  const air = { effects, plane: 'front', tick: scene.game.tickCount, cameraX: 0 };
  drawAmbient(painter, { ...air, colors, sprites });
}

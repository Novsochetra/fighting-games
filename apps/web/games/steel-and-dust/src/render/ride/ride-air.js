import { RENDER_SCALE } from '../../config.js';
import { drawAmbient } from '../scene/ambient/index.js';
import { scenePalette } from '../scene/scene-palette.js';
import { layerTopOf } from './shaft.js';

// an effect of the ride's own air plays over the whole ride, or only over `during` ([from, to],
// shares of the ride): leaves that start to stream past halfway, a flash near the top
export const airDuring = (effects, progress) =>
  effects.filter(({ during }) => !during || (progress >= during[0] && progress < during[1]));

// an effect laid on one of the shaft's pictures (`layer`, its rows the picture's own) scrolls
// with that picture, so a ripple on the grotto's roof never stands still while the rock goes by
function drawOnLayer(painter, { effect, air, layout, art }) {
  const top = layout && layerTopOf(art, layout, effect.layer);
  if (typeof top !== 'number') {
    return;
  }

  const { context } = painter;
  context.save();
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, top * RENDER_SCALE);
  drawAmbient(painter, { ...air, effects: [effect] });
  context.restore();
}

export function drawRideAir(painter, { scene, art, progress = 0, layout = null }) {
  if (!art?.ambient) {
    return;
  }

  const colors = scenePalette(scene.theme).ambient;
  const sprites = scene.backdrop.zoneScenes?.fx ?? null;
  const effects = airDuring(art.ambient, progress);
  const air = { plane: 'front', tick: scene.game.tickCount, cameraX: 0, colors, sprites };

  drawAmbient(painter, { ...air, effects: effects.filter((effect) => !effect.layer) });
  effects
    .filter((effect) => effect.layer)
    .forEach((effect) => drawOnLayer(painter, { effect, air, layout, art }));
}

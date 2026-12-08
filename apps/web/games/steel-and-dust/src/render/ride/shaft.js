import { VIEW_HEIGHT } from '../../config.js';
import { isDrawable } from './ride-art.js';
import { drawPlate, zonePlate } from '../scene/zone-plates.js';
import { sceneSpan } from '../scene/zone-scenes.js';

// a shaft layer is a tall picture standing `from` pixels past the edge of the zone left (above it
// on a lift, below it in a fall), scrolled at its own `parallax` share of the ride; `repeat`
// stacks copies of it on through the shaft
function layerTops(layer, { image, scroll, direction, shaftHeight }) {
  const moved = Math.round(scroll * (layer.parallax ?? 1));
  const from = layer.from ?? 0;
  const span = layer.repeat ? Math.max(image.height, shaftHeight - from) : image.height;
  const count = Math.ceil(span / image.height);

  return Array.from({ length: count }, (_, i) => {
    const near = from + i * image.height;

    return direction > 0 ? moved - near - image.height : VIEW_HEIGHT - moved + near;
  }).filter((top) => top < VIEW_HEIGHT && top + image.height > 0);
}

function drawLayer(context, { layer, layout }) {
  const { image } = layer.picture;
  for (const top of layerTops(layer, { image, ...layout })) {
    context.drawImage(image, 0, top);
  }
}

export function drawShaft(painter, { art, layout, plane }) {
  for (const layer of art?.shaft.layers ?? []) {
    const front = Boolean(layer.front);
    if (front === (plane === 'front') && isDrawable(layer.picture)) {
      drawLayer(painter.context, { layer, layout });
    }
  }
}

// the far plates behind the shaft, the one of the zone left fading into the one of the zone ahead,
// where their cameras left them
export function drawPlates(painter, { progress, scene, ride }) {
  const { mission, backdrop, game } = scene;
  const index = game.stage.zoneIndex;
  const zoneScenes = backdrop.zoneScenes;
  const left = { span: sceneSpan(mission, index), cameraX: ride.from.cameraX };
  const ahead = { span: sceneSpan(mission, index + 1), cameraX: ride.to.cameraX, alpha: progress };

  const { context } = painter;
  drawPlate(context, zonePlate(zoneScenes, mission.zones[index]), left);
  drawPlate(context, zonePlate(zoneScenes, mission.zones[index + 1]), ahead);
}

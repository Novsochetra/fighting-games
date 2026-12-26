import { drawAmbientEffect } from './ambient/index.js';
import { layerShare } from './layer-share.js';

// what moves between a zone's far layers: the effects a layer names in `airBehind` (haze behind the
// trees, a far flock, light on the lake) are drawn just before it, and thin out at its zone's ends as
// the plate does, whatever fades the layer has within the zone. Only pictures (`loops`, `npLife`) may
// be asked for here
export function drawAirBehind(context, { layer, zone, index, cut }, look) {
  if (!layer.airBehind) {
    return;
  }

  const { mission, cameraX } = look;
  const { share } = layerShare({ fade: layer.fade }, { mission, index, zone, cameraX, cut });
  if (share <= 0) {
    return;
  }

  const { tick, game, zoneScenes } = look;
  const place = { cameraX: cameraX - zone.left, zoneLeft: zone.left };
  const air = { ...place, tick, game, sprites: zoneScenes.fx, share };
  for (const effect of layer.airBehind) {
    drawAmbientEffect({ context }, { ...air, effect });
  }
}

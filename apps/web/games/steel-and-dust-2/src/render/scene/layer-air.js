import { createPainter } from '../painter.js';
import { drawAmbientEffect } from './ambient/index.js';
import { layerShare } from './layer-share.js';

// a layer that runs up to a hard line stands whole however far off its zone is, but what moves behind
// it comes in with the zone's own plate, or it would cross the sky of every zone before
const cutOnceIn = ({ zone, cut }, cameraX) =>
  cut?.from === -Infinity && cameraX < zone.left ? null : cut;

// what moves between a zone's far layers: the effects a layer names in `airBehind` (haze behind the
// trees, a far flock, light on the lake) are drawn just before it, and thin out at its zone's ends as
// the plate does, whatever fades the layer has within the zone, and even if the layer stands whole
// outside it. Pictures (`loops`, `npLife`) and `mist` may be asked for here
export function drawAirBehind(context, placed, look) {
  const { layer, zone, index } = placed;
  if (!layer.airBehind) {
    return;
  }

  const { mission, cameraX } = look;
  const cut = cutOnceIn(placed, cameraX);
  const { share } = layerShare({ fade: true }, { mission, index, zone, cameraX, cut });
  if (share <= 0) {
    return;
  }

  const { tick, game, zoneScenes, colors } = look;
  const painter = createPainter(context);
  const place = { cameraX: cameraX - zone.left, zoneLeft: zone.left };
  const air = { ...place, tick, game, sprites: zoneScenes.fx, share, colors };
  for (const effect of layer.airBehind) {
    drawAmbientEffect(painter, { ...air, effect });
  }
}

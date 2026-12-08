import { clamp } from '../../lib/math.js';
import { zoneShare } from './zone-plates.js';

// a layer may give way within its own zone (`fadeOut`: from and to, the camera's offset into it),
// where the view comes too close for it
function fadedOut(layer, zone, cameraX) {
  if (!layer.fadeOut) {
    return 1;
  }

  const [from, to] = layer.fadeOut;

  return 1 - clamp((cameraX - zone.left - from) / (to - from), 0, 1);
}

// how much of a layer shows, and whether it is veiled at all: a layer with `fade` shows as much as
// its zone's plate does, so a slow layer whose one copy is still on screen past its zone fades out
// with it; one cut to its stretch (`cut`, zone-cut.js) shows whole
export function layerShare(layer, { mission, index, zone, cameraX, cut = null }) {
  const plate = layer.fade && !cut ? zoneShare(mission, index, cameraX) : 1;

  return {
    share: plate * fadedOut(layer, zone, cameraX),
    veiled: Boolean(layer.fade || layer.fadeOut),
  };
}

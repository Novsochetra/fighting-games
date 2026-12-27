import { drawPassingDevils } from './ambient/far-devils.js';
import { drawWading } from './wading/draw-wading.js';

// what is seen on a layer and behind all that is nearer: whoever wades its water, dust devils on its plain
export function drawAmong(context, { zone, layer }, look) {
  const { fx } = look.zoneScenes;
  if (layer.pools) {
    drawWading(context, layer.pools, { ...look, zone, fx });
  }

  if (layer.devils) {
    const { devils } = layer;
    const cameraX = look.cameraX - zone.left;
    drawPassingDevils({ context }, { devils, tick: look.tick, cameraX, sprites: fx });
  }
}

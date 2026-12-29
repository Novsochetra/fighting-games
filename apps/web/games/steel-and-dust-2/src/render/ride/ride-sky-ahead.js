import { VIEW_HEIGHT } from '../../config.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawSky } from '../draw-scene.js';

// a lift that comes up over a rim into the open (`skyAhead`) finds the sky of the zone ahead already
// there: it stands behind the shaft, still but for that share of the way left, and the rim sinks to
// uncover it, instead of coming down with the zone's ground as one picture
export const opensAhead = (art) => Boolean(art?.skyAhead);

export function skyAheadRow(art, { scroll, travel }) {
  const left = travel - scroll;

  return !opensAhead(art) || left >= VIEW_HEIGHT ? null : -Math.round(left * art.skyAhead);
}

export function drawSkyAhead(painter, { scene, ride, art, layout }) {
  const row = skyAheadRow(art, layout);
  if (row === null) {
    return;
  }

  const { context } = painter;
  context.save();
  const setLayer = createCameraTransform(context, scene.game, row);
  drawSky(painter, setLayer, { ...scene, cameraX: ride.to.cameraX, riding: true });
  context.restore();
}

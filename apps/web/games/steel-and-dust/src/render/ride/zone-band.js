import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawScene } from '../draw-scene.js';

// each zone is drawn whole, as the camera saw it, shifted down (or up) the screen and cut to its
// own screen's height, so neither paints over the shaft between them. Under open sky (`openAir`)
// a band carries only what stands on its ground, uncut, so nothing ends on a straight line in the
// air, and what hangs off it a screen away still rides with it; its sky is laid apart and still
// (open-sky.js)
export function drawZoneBand(painter, { view, scene, cameraX, offsetY, openAir }) {
  if (Math.abs(offsetY) >= VIEW_HEIGHT * (openAir ? 2 : 1)) {
    return;
  }

  const { context } = painter;
  context.save();
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  if (!openAir) {
    context.beginPath();
    context.rect(0, offsetY, VIEW_WIDTH, VIEW_HEIGHT);
    context.clip();
  }

  const setLayer = createCameraTransform(context, scene.game, offsetY);
  const look = { riders: false, sky: !openAir };
  drawScene(painter, { view, setLayer, scene: { ...scene, cameraX }, ...look });
  context.restore();
}

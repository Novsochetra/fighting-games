import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawScene } from '../draw-scene.js';

// each zone is drawn whole, as the camera saw it, shifted down (or up) the screen and cut to its
// own screen's height, so neither paints over the shaft between them
export function drawZoneBand(painter, { view, scene, cameraX, offsetY }) {
  if (Math.abs(offsetY) >= VIEW_HEIGHT) {
    return;
  }

  const { context } = painter;
  context.save();
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  context.beginPath();
  context.rect(0, offsetY, VIEW_WIDTH, VIEW_HEIGHT);
  context.clip();

  const setLayer = createCameraTransform(context, scene.game, offsetY);
  drawScene(painter, { view, setLayer, scene: { ...scene, cameraX }, riders: false });
  context.restore();
}

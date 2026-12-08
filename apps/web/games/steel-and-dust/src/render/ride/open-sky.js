import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawSky } from '../draw-scene.js';
import { createPainter } from '../painter.js';

// under open sky (`openAir` ride art) the zones' skies are not carried on their bands: the zone
// left's stays still behind the ride as it was, and the zone ahead's fades in over it, as it will
// stand, across `skyFade` of the ride (from and to, shares of the ride), so the first frame of the
// ride is the last before it and the last is the first after it
const SKY_FADE = [0.4, 0.65];

// a sky part of the way in is laid on a canvas of its own and set down faded as one picture, since
// its plates and layers set their own alpha as they draw
function drawFadedSky(painter, { view, scene, alpha }) {
  const width = VIEW_WIDTH * RENDER_SCALE;
  const height = VIEW_HEIGHT * RENDER_SCALE;
  view.rideSky ??= view.loaders.createCanvas(width, height);

  const sky = view.rideSky.getContext('2d');
  sky.setTransform(1, 0, 0, 1, 0, 0);
  sky.clearRect(0, 0, width, height);

  drawSky(createPainter(sky), createCameraTransform(sky, scene.game), scene);

  const { context } = painter;
  context.setTransform(1, 0, 0, 1, 0, 0);
  context.globalAlpha = alpha;
  context.drawImage(view.rideSky, 0, 0);
  context.globalAlpha = 1;
}

export function drawOpenSky(painter, { view, scene, ride, art, progress }) {
  const [from, to] = art.skyFade ?? SKY_FADE;
  const share = clamp((progress - from) / (to - from), 0, 1);

  const setLayer = createCameraTransform(painter.context, scene.game);
  painter.context.save();
  const left = { ...scene, cameraX: ride.from.cameraX, riding: true };
  const ahead = { ...scene, cameraX: ride.to.cameraX, riding: true };
  drawSky(painter, setLayer, share < 1 ? left : ahead);
  if (share > 0 && share < 1) {
    drawFadedSky(painter, { view, scene: ahead, alpha: share });
  }

  painter.context.restore();
}

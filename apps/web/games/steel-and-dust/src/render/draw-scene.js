import { drawWorld } from './draw-world.js';
import { drawAmbient } from './scene/ambient/index.js';
import { drawCanopyRustle } from './scene/canopy-rustle.js';
import { drawCrownCover } from './scene/crown-cover.js';
import { drawForeground } from './scene/foreground/index.js';
import { drawPaintedBackdrop, drawPaintedFronts } from './scene/painted-backdrop.js';
import { drawZoneScenes } from './scene/zone-scenes.js';
import { scenePalette } from './scene/scene-palette.js';
import { drawSceneAir, zonesHaveAir } from './scene/scene-air.js';

function drawAir(painter, setLayer, scene, plane) {
  setLayer(0, true);

  const { game, backdrop, theme, cameraX } = scene;
  const colors = scenePalette(theme).ambient;
  const tick = game.tickCount;
  drawAmbient(painter, { effects: backdrop.ambient, plane, tick, cameraX, colors, game });
  drawSceneAir(painter, { scene, colors, plane });
}

// what hangs between the fight and the viewer: the road's and the zone's fronts, the light that
// plays over them (air on the `over` plane: a bolt on a mast that stands in front) and the rubble
function drawFronts(painter, setLayer, scene) {
  drawPaintedFronts(painter, setLayer, scene);
  drawZoneScenes(painter, setLayer, scene, 'front');
  if (zonesHaveAir(scene.backdrop, 'over')) {
    drawAir(painter, setLayer, scene, 'over');
  }

  const { game, cameraX, theme } = scene;
  setLayer(0, true);
  drawForeground(painter, cameraX, scenePalette(theme).rubble, game.tickCount);
}

// everything behind the road: its far plates and layers, the zone's own, and the air among them
export function drawSky(painter, setLayer, scene) {
  drawPaintedBackdrop(painter, setLayer, scene);
  drawZoneScenes(painter, setLayer, scene, 'back');
  drawCanopyRustle(painter, setLayer, scene);
  drawAir(painter, setLayer, scene, 'back');
}

// the road as the camera sees it, from the painted sky to the rubble in front of the fighters;
// on a ride it is drawn once for the zone left and once for the zone ahead, each without the
// heroes, who ride between them, and without what hangs in front, which would ride with the zone
// (render/ride/), which lays each zone's sky apart (`sky` false)
export function drawScene(painter, { view, setLayer, scene, riders = true, sky = true }) {
  if (sky) {
    drawSky(painter, setLayer, scene);
  }

  const { game, cameraX } = scene;
  setLayer(-cameraX, true);
  drawWorld(painter, { game, view, cameraX, riders });

  drawCrownCover(painter, setLayer, scene);
  drawAir(painter, setLayer, scene, 'front');

  if (riders) {
    drawFronts(painter, setLayer, scene);
  }
}

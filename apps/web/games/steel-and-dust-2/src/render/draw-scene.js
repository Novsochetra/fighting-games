import { drawAgain } from './draw-fighters.js';
import { drawWorld } from './draw-world.js';
import { fallenOnPlates } from './fighters/fallen.js';
import { drawAmbient } from './scene/ambient/index.js';
import { drawStreamFar, drawStreamFront } from './scene/bat-stream/draw-stream.js';
import { drawCanopyRustle } from './scene/canopy-rustle.js';
import { drawCrownCover } from './scene/crown-cover.js';
import { drawFloodBack, drawFloodNear } from './scene/clear-water/draw-water.js';
import { drawForeground } from './scene/foreground/index.js';
import { drawUnderDims } from './scene/front-dim.js';
import { drawPaintedBackdrop, drawPaintedFronts } from './scene/painted-backdrop.js';
import { drawGallop } from './scene/gallop/draw-gallop.js';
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

// what drifts on the water nearest the viewer (air on the `near` plane): over that water, under the
// plants at the screen's foot
function drawNearAir(painter, setLayer, scene) {
  if (zonesHaveAir(scene.backdrop, 'near')) {
    drawAir(painter, setLayer, scene, 'near');
  }
}

// clear water goes on before the road, nearer the viewer; silt has nothing there
function drawNearFlood(painter, setLayer, scene) {
  if (scene.backdrop.flood?.clear) {
    setLayer(0, true);
    drawFloodNear(painter, { ...scene, art: scene.backdrop.flood });
  }
}

// one who fell off a ride lies on the bed's own line, in front of the plates of it that lie before the ride's feet
function drawFallen(painter, setLayer, { game, view, cameraX }) {
  const fallen = fallenOnPlates(game);
  if (fallen.length > 0) {
    setLayer(-cameraX, true);
    drawAgain(painter, { game, view, shapeOnly: true }, fallen);
  }
}

// what hangs between the fight and the viewer: the road's and the zone's fronts, the light that
// plays over them (air on the `over` plane: a bolt on a mast that stands in front) and the rubble
function drawFronts(painter, setLayer, scene) {
  drawNearFlood(painter, setLayer, scene);
  drawNearAir(painter, setLayer, scene);
  drawPaintedFronts(painter, setLayer, scene);
  drawZoneScenes(painter, setLayer, scene, 'front');
  if (zonesHaveAir(scene.backdrop, 'over')) {
    drawAir(painter, setLayer, scene, 'over');
  }

  const { game, cameraX, theme } = scene;
  setLayer(0, true);
  drawForeground(painter, cameraX, scenePalette(theme).rubble, game.tickCount);
  drawStreamFront(painter, scene.backdrop.bats, scene);
}

function drawFarFlood(painter, setLayer, scene) {
  if (scene.backdrop.flood) {
    setLayer(0, true);
    drawFloodBack(painter, { ...scene, art: scene.backdrop.flood });
  }
}

// everything behind the road: its far plates and layers, the zone's own, and the air among them
export function drawSky(painter, setLayer, scene) {
  drawPaintedBackdrop(painter, setLayer, scene);
  drawZoneScenes(painter, setLayer, scene, 'back');
  drawCanopyRustle(painter, setLayer, scene);
  drawFarFlood(painter, setLayer, scene);
  drawAir(painter, setLayer, scene, 'back');
  drawStreamFar(painter, scene.backdrop.bats, scene);
}

// who runs far out on a lake goes by behind what stands nearer than this, before what is further off
const FAR_OUT = 0.5;

const farOnTheLake = (painter, { view, scene: { game, cameraX } }) => ({
  depth: FAR_OUT,
  draw: () => drawGallop(painter, { game, view, cameraX }, 'far'),
});

// the road as the camera sees it, from the painted sky to the rubble in front of the fighters;
// on a ride it is drawn once for the zone left and once for the zone ahead, each without the
// heroes, who ride between them, and without what hangs in front, which would ride with the zone
// (render/ride/), which lays each zone's sky apart (`sky` false)
export function drawScene(painter, { view, setLayer, scene, riders = true, sky = true }) {
  if (sky) {
    drawSky(painter, setLayer, { ...scene, among: farOnTheLake(painter, { view, scene }) });
  }

  const { game, cameraX } = scene;
  setLayer(-cameraX, true);
  drawWorld(painter, { game, view, cameraX, riders, setLayer });

  drawCrownCover(painter, setLayer, scene);
  drawUnderDims(painter, setLayer, scene, (front, setFront) => {
    // on a ride the rock laid bare before the water hides what drifts on it
    if (!riders) {
      drawNearAir(front, setFront, scene);
    }

    drawAir(front, setFront, scene, 'front');

    if (riders) {
      drawFronts(front, setFront, scene);
      drawFallen(front, setFront, { game, view, cameraX });
    }
  });
}

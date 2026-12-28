import { RENDER_SCALE } from '../config.js';
import { createCameraTransform } from './camera-transform.js';
import { drawScene } from './draw-scene.js';
import { drawRide } from './ride/draw-ride.js';
import { isRiding } from '../sim/stage/exits.js';
import { drawHud } from './hud/draw-hud.js';
import { drawPlayWords } from './hud/play-words.js';
import { drawLoadingScreen } from './overlays/loading-screen.js';
import { pixelate } from './overlays/mosaic.js';
import { drawOverlays, drawScreenFlashes } from './overlays/overlays.js';
import { drawVignette } from './overlays/vignette.js';
import { missionWipe, mosaicBlock } from './overlays/wipe-timing.js';
import { missionOf } from '../sim/stage/mission.js';
import { sceneLoaded } from './scene-loaded.js';
import { coverShakenEdges } from './shake-edges.js';
import { backdropFor } from './scene/backdrop.js';
import { drawEclipseLight } from './scene/eclipse/draw-light.js';
import { drawZoneGrade } from './scene/zone-grade.js';

// the title has no run to show, and once the last mission clears the run is over: the credits and
// the clear menu stand over the bare road, with no HUD, card or loot summary under them
const MODES_WITHOUT_HUD = new Set(['title', 'clear']);

function drawRoad(painter, { view, scene }) {
  const { game } = scene;
  if (isRiding(game)) {
    drawRide(painter, { view, scene });
    coverShakenEdges(painter.context, { game, view, shake: null });

    return;
  }

  const setLayer = createCameraTransform(painter.context, game);
  drawScene(painter, { view, setLayer, scene });
  coverShakenEdges(painter.context, { game, view, shake: setLayer.shake });
}

export function drawFight(game, view) {
  const { painter } = view;
  const { context } = painter;
  const cameraX = Math.round(game.camera.x);
  const mission = missionOf(game);
  const { theme } = mission;
  const scene = { game, backdrop: backdropFor(view, theme), theme, cameraX, mission };
  drawRoad(painter, { view, scene });

  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  // a road whose sun is eaten has one light for all its zones, in place of a grade for each
  (scene.backdrop?.eclipse ? drawEclipseLight : drawZoneGrade)(painter, scene);
  drawScreenFlashes(painter, game);
  drawVignette(painter, game, view);
}

export function renderFrame(game, view) {
  const painter = view.painter;
  const context = painter.context;
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  context.globalAlpha = 1;
  if (!sceneLoaded(view, game)) {
    drawLoadingScreen(painter, view);
    return;
  }

  drawFight(game, view);
  drawPlayWords(painter, game);
  const wipe = missionWipe(game);
  if (wipe) {
    pixelate(painter, view, mosaicBlock(wipe));
  }

  if (!MODES_WITHOUT_HUD.has(game.mode)) {
    drawHud(painter, game, view);
  }

  drawOverlays(painter, { game, view });
}

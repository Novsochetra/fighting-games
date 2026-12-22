import { VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { layoutMission } from '../../../../src/data/missions/layout.js';
import { settleFloods } from '../../../../src/sim/hazards/flood-rise.js';
import { createRoadHazards } from '../../../../src/sim/hazards/road-hazards.js';
import { terrainFor } from '../../../../src/sim/reset-run.js';
import { seekTo } from '../timeline/seek.js';
import { settleTopples } from '../timeline/settle-topples.js';

// an edited spec is laid out as the game lays out its missions and put in the game's list, and
// in the tour's own (the frame's modules are not the page's); the run on that mission takes its
// new ground, decks, jars, fences, covers and towers to fell at once, keeping its boats and planks
export function showMission({ handle, game }, index, spec) {
  const mission = layoutMission(spec, index);
  MISSIONS[index] = mission;
  handle.missions[index] = mission;

  if (game.missionIndex === index) {
    const { breakables, fences, covers, topples } = createRoadHazards(mission);
    Object.assign(game, { breakables, fences, covers, topples });
    game.terrain = terrainFor(mission, game);
    settleTopples(game, mission, game.player.x);
    settleFloods(game, game.player.x);
  }

  redraw(handle);

  return mission;
}

// a painted layer moved in the editor is moved in the loaded scene the game draws from, which holds
// each layer's picture with its fields
function showLayers(scenes, name, written) {
  for (const plane of ['layers', 'fronts']) {
    (written[plane] ?? []).forEach((layer, i) => {
      const shown = scenes.byName[name]?.[plane][i];
      if (shown) {
        Object.assign(shown, { shiftX: layer.shiftX, offsetY: layer.offsetY });
      }
    });
  }
}

export function showBackdrop({ handle }, theme, spec) {
  const scenes = handle.view()?.backdrops[theme]?.zoneScenes;
  if (scenes) {
    Object.entries(spec.scenes ?? {}).forEach(([name, written]) =>
      showLayers(scenes, name, written),
    );
  }

  redraw(handle);
}

export function showDoc(live, doc, spec) {
  if (typeof doc === 'number') {
    showMission(live, doc, spec);
  } else {
    showBackdrop(live, doc, spec);
  }
}

// the game draws a frame only when a tick has run; a frame drawn again shows an edit while paused
export function redraw(handle) {
  const view = handle.view();
  if (view) {
    view.drawnTick = null;
  }
}

// the camera held still for editing: no shake, kick or zoom punch moving the scene under the pointer
export function steadyCamera(camera) {
  Object.assign(camera, { shakeTime: 0, kickX: 0, kickY: 0 });
  camera.zoom.time = 0;
}

// looking along the road while editing moves the hero there (so play goes on from what is in view)
// and puts the camera where it was asked to be
const HERO_ON_SCREEN = 0.42;

export function lookAt({ handle, game }, cameraX) {
  const mission = MISSIONS[game.missionIndex];
  const last = mission.length - VIEW_WIDTH;
  seekTo(game, mission, Math.min(Math.max(cameraX, 0), last) + VIEW_WIDTH * HERO_ON_SCREEN);
  game.camera.x = Math.min(Math.max(Math.round(cameraX), game.stage.roadFrom ?? 0), last);
  steadyCamera(game.camera);
  redraw(handle);
}

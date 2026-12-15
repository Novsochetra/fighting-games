import { sceneLoaded } from '../../../../src/render/scene-loaded.js';
import { isRiding } from '../../../../src/sim/stage/exits.js';
import { showStatus } from './editor-panel.js';
import { notify } from './editor.js';
import { lookAt, steadyCamera } from './live-mission.js';

export function startEditing(context, { cameraX = null } = {}) {
  const { editor, live, time, tour } = context;
  if (isRiding(live.game)) {
    showStatus(context.panel, { text: 'Wait until the ride is over to edit.', tone: 'bad' });
    return;
  }

  if (tour.mission === null || live.game.mode !== 'play') {
    context.start();
  }

  context.wasPaused = time.paused;
  context.holding = { cameraX };
  Object.assign(editor, { editing: true, stale: true });
  holdWhenShown(context);

  context.overlay.hidden = false;
  context.overlay.focus({ preventScroll: true });

  notify(editor);
}

// the road is held still for editing once it is on screen: a mission just started still has its
// art to load and its reveal to play, which run on the tour's clock
export function holdWhenShown(context) {
  const { live, time, holding } = context;
  if (!holding) {
    return;
  }

  const view = live.handle.view();
  if (!view || !sceneLoaded(view, live.game) || live.game.fadeIn > 0) {
    time.paused = false;
    return;
  }

  context.holding = null;
  time.paused = true;
  context.refreshPause();
  if (holding.cameraX !== null) {
    lookAt(live, holding.cameraX);
  }

  steadyCamera(live.game.camera);
}

export function stopEditing(context) {
  const { editor, time } = context;
  context.holding = null;
  Object.assign(editor, { editing: false, hover: null });
  context.overlay.hidden = true;
  time.paused = context.wasPaused ?? time.paused;
  context.refreshPause();
  notify(editor);
}

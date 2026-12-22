import { installAudioUnlock } from '../../../../packages/audio/src/install-unlock.js';
import { createArcadeExit } from '../../../../packages/host/src/arcade-exit.js';
import { writeJson } from '../../../../packages/host/src/json-storage.js';
import { canVibrate, buzzPhone, rumblePad } from '../../../../packages/input/src/rumble.js';
import { startLoop } from '../../../../packages/screen/src/frame-loop.js';
import { createFullscreen } from '../../../../packages/screen/src/fullscreen.js';
import { installGestureGuards } from '../../../../packages/screen/src/gesture-guards.js';
import { createSafeArea } from '../../../../packages/screen/src/safe-area.js';
import { createAudio } from '../audio/audio.js';
import { SETTINGS_KEY } from '../data/settings.js';
import { Controls } from '../input/controls.js';
import { installInput } from '../input/install-input.js';
import { createPad } from '../input/pad.js';
import { installTouch } from '../input/touch.js';
import { loadPictures } from '../ui/pictures.js';
import { App } from './app.js';
import { Pacer } from './pacer.js';
import { readSettings } from './read-settings.js';
import { Stage } from './stage.js';
import { WorldStore } from './world-store.js';

const LONGEST_FRAME_MS = 1000;

function createRumble(window, { settings, controls }) {
  const { navigator } = window;

  return (pattern) => {
    if (!settings.rumble || !canVibrate(window)) {
      return;
    }

    if (controls.device === 'pad') {
      rumblePad(navigator, pattern);
    } else if (controls.device === 'touch') {
      buzzPhone(navigator, Math.round(pattern[0].ms / 4));
    }
  };
}

const firstDevice = (window) =>
  window.matchMedia('(pointer: coarse)').matches ? 'touch' : 'mouse';

function watchPage(window, app) {
  const { document } = window;
  const worldCanvas = document.getElementById('world');
  window.addEventListener('resize', () => app.stage.resize());
  document.addEventListener('visibilitychange', () => document.hidden && app.flights.pause());
  worldCanvas.addEventListener('webglcontextlost', (event) => event.preventDefault());
  worldCanvas.addEventListener('webglcontextrestored', () => window.location.reload());
}

function makeStage(window) {
  const { document } = window;

  return new Stage({
    window,
    worldCanvas: document.getElementById('world'),
    cardCanvas: document.getElementById('cards'),
    safeArea: createSafeArea(document, window),
  });
}

function makeParts(window, { controls, touch }) {
  const { document, location, history, localStorage: storage } = window;
  const settings = readSettings(storage);
  const stage = makeStage(window);

  return {
    window,
    stage,
    settings,
    controls,
    audio: createAudio(window, () => settings),
    pacer: new Pacer(stage),
    pictures: loadPictures(document),
    fullscreen: createFullscreen({ document, screen: window.screen }),
    store: (value) => writeJson(storage, SETTINGS_KEY, value),
    leave: createArcadeExit({ location, history, referrer: document.referrer }),
    rumble: createRumble(window, { settings, controls }),
    onScreen: (isFlying) => touch.show(isFlying),
  };
}

export function boot(window) {
  const { document } = window;
  const layer = document.getElementById('touch');
  const controls = new Controls(createPad(window.navigator), { device: firstDevice(window) });
  const touch = installTouch({ window, layer, controls });
  const parts = makeParts(window, { controls, touch });

  const { stage } = parts;
  const worlds = new WorldStore({
    renderer: stage.renderer,
    onReady: () => app.worldReady(),
    onError: (error) => showFault(document, error),
  });
  const app = new App({ ...parts, worlds });

  const { audio, settings, pacer } = parts;
  pacer.choose(settings.quality);
  installAudioUnlock({ window, document, audio });
  installGestureGuards({ window, document, root: document.body, surfaces: [layer] });

  const isFlying = () => app.isFlying();
  const surface = document.getElementById('cards');
  const wakeTouch = () => touch.show(true);
  installInput({ window, document, surface, controls, stage, isFlying, wakeTouch });

  watchPage(window, app);
  worlds.want(app.mapId());
  startLoop(window, (milliseconds) => app.frame(milliseconds), {
    longestFrameMs: LONGEST_FRAME_MS,
  });

  return app;
}

export function showFault(document, error) {
  const note = document.getElementById('fault');
  note.hidden = false;
  note.querySelector('.fault-reason').textContent = error.message.split('\n')[0];
  throw error;
}

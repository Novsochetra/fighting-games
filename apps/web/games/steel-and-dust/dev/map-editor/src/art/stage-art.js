import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';
import { createView } from '../../../../src/render/create-view.js';
import { drawScreen } from './draw-screen.js';
import { stageOfMap } from './stage-of-map.js';

// the page sits two folders under the game's own, where its assets are
const BASE_URL = '../../';

function createArtView(window, { baseUrl, loaded }) {
  const createCanvas = (width, height) =>
    Object.assign(window.document.createElement('canvas'), { width, height });
  // the loader marks a sprite ready in its own onload, which runs after this listener
  const createImage = () => {
    const image = new window.Image();
    image.addEventListener('load', () => window.setTimeout(loaded));

    return image;
  };

  const context = createCanvas(1, 1).getContext('2d');

  return createView({ context, createCanvas, createImage, baseUrl });
}

export function screensInSpan(span, length) {
  const first = Math.max(0, Math.floor(span.left / VIEW_WIDTH));
  const last = Math.min(Math.ceil(length / VIEW_WIDTH) - 1, Math.floor(span.right / VIEW_WIDTH));

  return Array.from({ length: Math.max(0, last - first + 1) }, (_, i) => first + i);
}

function renderScreen(view, { stage, screen, createCanvas }) {
  const canvas = createCanvas(VIEW_WIDTH * RENDER_SCALE, VIEW_HEIGHT * RENDER_SCALE);
  drawScreen(canvas.getContext('2d'), { stage, view, cameraX: screen * VIEW_WIDTH });

  return canvas;
}

export function createStageArt(window, { baseUrl = BASE_URL } = {}) {
  let redraw = () => {};
  let shown = { map: null, index: -1, stage: null, screens: new Map() };
  const loaded = () => {
    shown.screens.clear();
    redraw();
  };
  const view = createArtView(window, { baseUrl, loaded });

  function screenCanvas(screen) {
    if (!shown.screens.has(screen)) {
      const createCanvas = view.loaders.createCanvas;
      shown.screens.set(screen, renderScreen(view, { stage: shown.stage, screen, createCanvas }));
    }

    return shown.screens.get(screen);
  }

  return {
    watch(callback) {
      redraw = callback;
    },

    draw(context, { map, index, span }) {
      if (shown.map !== map || shown.index !== index) {
        shown = { map, index, stage: stageOfMap(map, index), screens: new Map() };
      }

      if (!shown.stage) {
        return;
      }

      context.imageSmoothingEnabled = false;
      for (const screen of screensInSpan(span, shown.stage.mission.length)) {
        context.drawImage(screenCanvas(screen), screen * VIEW_WIDTH, 0, VIEW_WIDTH, VIEW_HEIGHT);
      }
    },
  };
}

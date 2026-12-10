import { readPalette } from './draw/palette.js';
import { drawMap } from './draw/draw-map.js';
import { fitView } from './draw/view.js';
import { createEditorState, mapOf } from './edit/editor-state.js';
import { LIVE_CHANNEL } from './live.js';
import { element, replaceContent } from './ui/dom.js';
import { createActions } from './ui/editor-actions.js';
import { renderFields } from './ui/fields.js';
import { shownMarks } from './ui/marks.js';
import { renderPalette } from './ui/palette.js';
import { installPointer } from './ui/pointer.js';
import { renderProblems } from './ui/problems.js';
import { createStore } from './ui/store.js';
import { renderToolbar } from './ui/toolbar.js';

// what the panels show: the view and the frame move with the pointer, which redraws only the map
const PANEL_KEYS = [
  'history',
  'selection',
  'tool',
  'status',
  'current',
  'grid',
  'frame',
  'art',
  'saved',
  'marks',
  'heat',
];

function layout(document, root) {
  const parts = {
    toolbar: element(document, 'header', { className: 'map-editor-bar' }),
    canvas: element(document, 'canvas', { className: 'map-canvas' }),
    side: element(document, 'aside', { className: 'map-side' }),
  };
  root.append(
    parts.toolbar,
    element(document, 'main', { className: 'map-stage' }, [parts.canvas]),
    parts.side,
  );

  return parts;
}

function renderPanels(document, parts, context) {
  const { store, kit, actions, storage } = context;
  replaceContent(parts.toolbar, renderToolbar(document, { store, kit, actions }));

  const map = mapOf(store.get());
  replaceContent(
    parts.side,
    renderPalette(document, { store, kit, storage }),
    renderFields(document, { store, kit }),
    renderProblems(document, { map, kit }),
  );
}

function fitCanvas(window, canvas) {
  const ratio = window.devicePixelRatio || 1;
  const { width, height } = canvas.getBoundingClientRect();
  canvas.width = Math.round(width * ratio);
  canvas.height = Math.round(height * ratio);

  return { width, height, ratio };
}

function drawer(window, parts, { store, kit, size }) {
  const context2d = parts.canvas.getContext('2d');
  let queued = false;

  return () => {
    if (queued) {
      return;
    }

    queued = true;
    window.requestAnimationFrame(() => {
      queued = false;

      const state = store.get();
      const palette = readPalette(parts.canvas, (node) => window.getComputedStyle(node), kit);
      const frameX = state.frame ? state.frameX : null;
      drawMap(context2d, {
        map: mapOf(state),
        kit,
        view: state.view,
        selection: state.selection,
        palette,
        frameX,
        art: state.art,
        index: state.current,
        marks: shownMarks(state, kit),
        size,
      });
    });
  };
}

export function mountEditor(root, { window, kit, game, maps, storage }) {
  const document = window.document;
  const parts = layout(document, root);
  const size = fitCanvas(window, parts.canvas);

  const store = createStore(createEditorState({ maps, view: fitView(kit, size) }));

  const channel = window.BroadcastChannel ? new window.BroadcastChannel(LIVE_CHANNEL) : null;
  const actions = createActions({ window, store, kit, game, channel, storage });
  actions.loadMarks();

  const context = { store, kit, actions, storage, size };
  const draw = drawer(window, parts, context);

  installPointer(parts.canvas, { store, kit });
  kit.art?.watch(draw);

  new window.ResizeObserver(() => {
    Object.assign(size, fitCanvas(window, parts.canvas));
    draw();
  }).observe(parts.canvas);

  let shown = store.get();
  store.subscribe((state) => {
    if (PANEL_KEYS.some((key) => state[key] !== shown[key])) {
      renderPanels(document, parts, context);
    }

    shown = state;
    draw();
  });

  renderPanels(document, parts, context);
  draw();

  return { store, actions };
}

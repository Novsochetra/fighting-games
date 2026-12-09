import { hitAt } from '../draw/hit-test.js';
import { bandHeight } from '../draw/draw-map.js';
import { panBy, toWorld, zoomAt } from '../draw/view.js';
import { insertPoint } from '../edit/map-edits.js';
import { commit, mapOf } from '../edit/editor-state.js';
import { segmentAt } from './segments.js';
import { dragTo, pressOn, release } from './pointer-edits.js';

const REACH_PX = 6;
const ZOOM_STEP = 1.1;

function pointOf(canvas, event) {
  const rect = canvas.getBoundingClientRect();

  return [event.clientX - rect.left, event.clientY - rect.top];
}

function onPress(canvas, { store, kit, pointer }) {
  return (event) => {
    const state = store.get();
    const spot = toWorld(state.view, pointOf(canvas, event));
    const reach = REACH_PX / state.view.zoom;
    const hit = hitAt(mapOf(state), kit, spot, { reach, band: bandHeight(state.view) });
    const pressed = pressOn(state, { hit, spot, kit, adding: event.shiftKey });

    canvas.setPointerCapture(event.pointerId);
    Object.assign(pointer, { drag: pressed.drag ?? null, last: pointOf(canvas, event) });
    store.update(() => pressed.state);
  };
}

function onMove(canvas, { store, kit, pointer }) {
  return (event) => {
    const point = pointOf(canvas, event);
    const { drag, last } = pointer;
    if (drag?.type === 'pan') {
      const moved = [point[0] - last[0], point[1] - last[1]];
      store.update((state) => ({ ...state, view: panBy(state.view, moved) }));
    } else if (drag) {
      store.update((state) => dragTo(state, { drag, spot: toWorld(state.view, point), kit }));
    }

    pointer.last = point;

    store.update((state) => {
      const x = toWorld(state.view, point)[0] - kit.screen.width / 2;

      return state.frame ? { ...state, frameX: x } : state;
    });
  };
}

function onRelease(store, pointer) {
  return () => {
    const { drag } = pointer;
    if (drag && drag.type !== 'pan') {
      store.update((state) => release(state, drag));
    }

    pointer.drag = null;
  };
}

function onDoubleClick(canvas, { store, kit }) {
  return (event) => {
    const state = store.get();
    const spot = toWorld(state.view, pointOf(canvas, event));
    const segment = segmentAt(mapOf(state), kit, spot, REACH_PX / state.view.zoom);
    if (segment) {
      const point = [Math.round(spot[0]), Math.round(kit.world.baseline - spot[1])];
      store.update((now) => commit(now, insertPoint(mapOf(now), segment, point)));
    }
  };
}

function onWheel(canvas, store) {
  return (event) => {
    event.preventDefault();

    const point = pointOf(canvas, event);
    const zooming = event.ctrlKey || event.metaKey;
    const factor = event.deltaY < 0 ? ZOOM_STEP : 1 / ZOOM_STEP;
    const pan = [-(event.deltaX || event.deltaY), 0];
    store.update((state) => ({
      ...state,
      view: zooming ? zoomAt(state.view, point, factor) : panBy(state.view, pan),
    }));
  };
}

export function installPointer(canvas, { store, kit }) {
  const pointer = { drag: null, last: null };
  const context = { store, kit, pointer };

  canvas.addEventListener('pointerdown', onPress(canvas, context));
  canvas.addEventListener('pointermove', onMove(canvas, context));
  canvas.addEventListener('pointerup', onRelease(store, pointer));
  canvas.addEventListener('dblclick', onDoubleClick(canvas, context));
  canvas.addEventListener('wheel', onWheel(canvas, store), { passive: false });
}

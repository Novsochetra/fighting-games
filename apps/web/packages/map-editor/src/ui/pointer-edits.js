import { stampPrefab } from '../edit/prefabs.js';
import { addItem, moveItems, movePoint } from '../edit/map-edits.js';
import { snap } from '../edit/snap.js';
import { commit, mapOf, preview } from '../edit/editor-state.js';

function placed(state, { kit, x }) {
  const map = mapOf(state);
  if (state.tool.prefab) {
    return stampPrefab(map, state.tool.prefab, x);
  }

  const { layer, create } = kit.kinds[state.tool.kind];

  return addItem(map, layer, { kind: state.tool.kind, x, ...create?.() });
}

function pressItem(state, { hit, spot, adding }) {
  const ref = { layer: hit.layer, index: hit.index };
  const kept = adding ? state.selection.filter((old) => old.index !== undefined) : [];
  const picked = kept.some((old) => old.layer === ref.layer && old.index === ref.index);
  const selection = picked ? kept : [...kept, ref];

  return {
    state: { ...state, selection },
    drag: { type: 'items', startX: spot[0], from: mapOf(state) },
  };
}

export function pressOn(state, { hit, spot, kit, adding }) {
  if (state.tool) {
    const map = placed(state, { kit, x: snap(spot[0], state.grid) });

    return { state: { ...commit(state, map), tool: null } };
  }

  if (hit?.type === 'point') {
    const selection = [{ layer: hit.layer, path: hit.path, point: hit.point }];
    const drag = { type: 'point', ref: hit, from: mapOf(state) };

    return { state: { ...state, selection }, drag };
  }

  if (hit?.type === 'item') {
    return pressItem(state, { hit, spot, adding });
  }

  return { state: adding ? state : { ...state, selection: [] }, drag: { type: 'pan' } };
}

function dragged(state, drag, spot, kit) {
  if (drag.type === 'point') {
    const height = snap(kit.world.baseline - spot[1], state.grid);

    return movePoint(drag.from, drag.ref, [snap(spot[0], state.grid), Math.max(0, height)]);
  }

  return moveItems(drag.from, state.selection, snap(spot[0] - drag.startX, state.grid));
}

export function dragTo(state, { drag, spot, kit }) {
  return preview(state, dragged(state, drag, spot, kit));
}

export function release(state, drag) {
  return commit(state, mapOf(state), drag.from);
}

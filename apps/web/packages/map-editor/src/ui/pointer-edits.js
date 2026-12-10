import { stampPrefab } from '../edit/prefabs.js';
import { addItem, moveItems, movePoint, setItemField, setItemProp } from '../edit/map-edits.js';
import { snap } from '../edit/snap.js';
import { commit, mapOf, preview } from '../edit/editor-state.js';
import { dragTiles, pressTiles } from '../edit/tile-tools.js';
import { hasDepth, laneAt } from '../draw/depth-strip.js';

function placed(state, { kit, x }) {
  const map = mapOf(state);
  if (state.tool.prefab) {
    return stampPrefab(map, state.tool.prefab, x);
  }

  const { layer, create } = kit.kinds[state.tool.kind];
  const standsInLane =
    hasDepth(kit, { kind: state.tool.kind }) && kit.layers[layer].type === 'objects';

  return addItem(map, layer, {
    kind: state.tool.kind,
    x,
    ...(standsInLane && { depth: 0 }),
    ...create?.(),
  });
}

function pressItem(state, { hit, spot, adding }) {
  const ref = { layer: hit.layer, index: hit.index };
  const kept = adding ? state.selection.filter((old) => old.index !== undefined) : [];
  const picked = kept.some((old) => old.layer === ref.layer && old.index === ref.index);
  const selection = picked ? kept : [...kept, ref];

  return {
    state: { ...state, selection },
    drag: { type: hit.strip ? 'depth' : 'items', start: spot, from: mapOf(state) },
  };
}

export function pressOn(state, { hit, spot, kit, adding }) {
  if (state.tool?.paint) {
    return pressTiles(state, { spot, kit });
  }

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

const itemIn = (map, ref) => map.layers.find((layer) => layer.id === ref.layer)?.items?.[ref.index];

function inLane(map, { refs, kit, lane }) {
  const itemOf = (ref) => itemIn(map, ref);
  const objects = refs.filter((ref) => itemOf(ref) && hasDepth(kit, itemOf(ref)));

  return objects.reduce(
    (moved, ref) => setItemField(moved, ref, { key: 'depth', value: lane }),
    map,
  );
}

function lifted(map, { refs, kit, dy }) {
  return refs.reduce((moved, ref) => {
    const item = itemIn(moved, ref);
    const key = item && kit.kinds[item.kind]?.lift;

    return key
      ? setItemProp(moved, ref, { key, value: Math.max(0, (item.props?.[key] ?? 0) - dy) })
      : moved;
  }, map);
}

function dragged(state, drag, spot, kit) {
  if (drag.type === 'point') {
    const height = snap(kit.world.baseline - spot[1], state.grid);

    return movePoint(drag.from, drag.ref, [snap(spot[0], state.grid), Math.max(0, height)]);
  }

  const dx = snap(spot[0] - drag.start[0], state.grid);
  if (drag.type !== 'depth') {
    const dy = snap(spot[1] - drag.start[1], state.grid);
    const moved = moveItems(drag.from, state.selection, [dx, dy]);

    return lifted(moved, { refs: state.selection, kit, dy });
  }

  const moved = moveItems(drag.from, state.selection, [dx, 0]);

  return inLane(moved, { refs: state.selection, kit, lane: laneAt(kit, spot[1]) });
}

export function dragTo(state, { drag, spot, kit }) {
  if (drag.type === 'tiles') {
    return dragTiles(state, { drag, spot, kit });
  }

  return preview(state, dragged(state, drag, spot, kit));
}

export function release(state, drag) {
  return commit(state, mapOf(state), drag.from);
}

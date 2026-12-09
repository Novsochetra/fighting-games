import { readJson, writeJson } from '../../../host/src/json-storage.js';
import { addPath } from '../edit/map-edits.js';
import { makePrefab } from '../edit/prefabs.js';
import { commit, mapOf } from '../edit/editor-state.js';
import { button, element } from './dom.js';
import { paintsTiles, tileSection } from './tile-palette.js';

const prefabsKey = (kit) => `map-editor.${kit.id}.prefabs`;

export const readPrefabs = (storage, kit) => readJson(storage, prefabsKey(kit), []);

function kindButtons(document, { store, kit }) {
  return Object.entries(kit.kinds ?? {})
    .filter(([, kind]) => kit.layers[kind.layer])
    .map(([id, kind]) => {
      const pick = () => store.update((state) => ({ ...state, tool: { kind: id } }));
      const node = button(document, kind.name ?? id, pick);
      node.classList.toggle('is-picked', store.get().tool?.kind === id);

      return node;
    });
}

const groundLayerId = (kit) =>
  Object.keys(kit.layers).find((id) => kit.layers[id].type === 'ground') ?? null;

// a new path is a low hump in the middle of the view, to be dragged into shape
function newPath(store, kit) {
  const layer = groundLayerId(kit);

  return () =>
    store.update((state) => {
      const middle = Math.round(state.view.x + kit.screen.width / 2);
      const points = [middle - 48, 0, middle - 16, 16, middle + 16, 16, middle + 48, 0];

      return commit(state, addPath(mapOf(state), layer, points));
    });
}

function savePrefab(store, { kit, storage, name }) {
  const { selection } = store.get();
  const items = selection.filter((ref) => ref.index !== undefined);
  const paths = selection.filter((ref) => ref.path !== undefined);
  const prefab = makePrefab(mapOf(store.get()), { name, items, paths });

  writeJson(storage, prefabsKey(kit), [...readPrefabs(storage, kit), prefab]);
  store.update((state) => ({ ...state, status: `Saved the prefab ${name}.` }));
}

function prefabSection(document, { store, kit, storage }) {
  const name = element(document, 'input', { attrs: { type: 'text', placeholder: 'Prefab name' } });
  const keep = () =>
    name.value.trim() && savePrefab(store, { kit, storage, name: name.value.trim() });
  const stamps = readPrefabs(storage, kit).map((prefab) =>
    button(document, prefab.name, () => store.update((state) => ({ ...state, tool: { prefab } }))),
  );

  return element(document, 'section', { className: 'map-prefabs' }, [
    element(document, 'h2', { text: 'Prefabs' }),
    ...stamps,
    name,
    button(document, 'Save picked as prefab', keep),
  ]);
}

export function renderPalette(document, { store, kit, storage }) {
  const ground = groundLayerId(kit) ? [button(document, 'Ground path', newPath(store, kit))] : [];
  const tiles = paintsTiles(kit) ? [tileSection(document, { store, kit })] : [];

  return element(document, 'div', { className: 'map-palette' }, [
    element(document, 'section', {}, [
      element(document, 'h2', { text: 'Add' }),
      ...kindButtons(document, { store, kit }),
      ...ground,
    ]),
    ...tiles,
    prefabSection(document, { store, kit, storage }),
  ]);
}

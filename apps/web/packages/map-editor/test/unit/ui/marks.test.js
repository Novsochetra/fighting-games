import { describe, expect, it } from 'vitest';
import { addMark, readMarks } from '../../../../map/src/play-marks.js';
import { createEditorState } from '../../../src/edit/editor-state.js';
import { createMarkActions, shownMarks } from '../../../src/ui/marks.js';
import { createStore } from '../../../src/ui/store.js';
import { KIT, testMap } from '../../support/test-map.js';

function memoryStorage() {
  const values = new Map();

  return {
    getItem: (key) => values.get(key) ?? null,
    setItem: (key, value) => values.set(key, value),
  };
}

const death = (map, x) => ({ map, kind: 'death', x, y: 170 });

function editorOn(storage, kit = KIT) {
  const maps = [
    { file: 'one.js', map: testMap() },
    { file: 'two.js', map: testMap() },
  ];
  const store = createStore(createEditorState({ maps, view: { x: 0, y: 0, zoom: 1 } }));
  const actions = createMarkActions({ store, kit, storage });
  actions.loadMarks();

  return { store, actions };
}

describe('the deaths of test plays on the map', () => {
  it("shows the open map's deaths only once the heat map is on", () => {
    const storage = memoryStorage();
    addMark(storage, 'test', death('one.js', 10));
    addMark(storage, 'test', death('two.js', 20));
    const { store } = editorOn(storage);

    expect(shownMarks(store.get(), KIT)).toEqual([]);

    store.update((state) => ({ ...state, heat: true }));

    expect(shownMarks(store.get(), KIT)).toEqual([death('one.js', 10)]);
  });

  it("finds a map's deaths by the id the kit gives it", () => {
    const storage = memoryStorage();
    const kit = { ...KIT, mapId: ({ index }) => index };
    addMark(storage, 'test', death(1, 30));
    const { store } = editorOn(storage, kit);

    store.update((state) => ({ ...state, heat: true, current: 1 }));

    expect(shownMarks(store.get(), kit)).toEqual([death(1, 30)]);
  });

  it("reads new deaths, and clears the open map's alone", () => {
    const storage = memoryStorage();
    const { store, actions } = editorOn(storage);
    addMark(storage, 'test', death('one.js', 10));
    addMark(storage, 'test', death('two.js', 20));

    actions.loadMarks();

    expect(store.get().marks).toHaveLength(2);

    actions.clearMarks();

    expect(store.get().marks).toEqual([death('two.js', 20)]);
    expect(readMarks(storage, 'test')).toEqual([death('two.js', 20)]);
  });
});

import { describe, expect, it } from 'vitest';
import {
  commit,
  createEditorState,
  isDirty,
  mapOf,
  markSaved,
  openMap,
  preview,
  redone,
  undone,
} from '../../../src/edit/editor-state.js';
import { snap } from '../../../src/edit/snap.js';
import { testMap } from '../../support/test-map.js';

const view = { x: 0, y: 0, zoom: 1 };

describe("the editor's state", () => {
  it('records a drag once, from where it started to where it was let go', () => {
    const first = testMap();
    const state = createEditorState({ maps: [{ file: 'a.js', map: first }], view });
    const step = preview(state, { ...first, name: 'Step' });
    const done = commit(step, { ...first, name: 'Done' }, first);

    expect(mapOf(step).name).toBe('Step');
    expect(done.history.past).toEqual([first]);
    expect(mapOf(undone(done))).toBe(first);
    expect(mapOf(redone(undone(done))).name).toBe('Done');
  });

  it('knows a map changed since it was saved, and keeps each map edits when another opens', () => {
    const maps = [
      { file: 'a.js', map: testMap() },
      { file: 'b.js', map: { ...testMap(), name: 'B' } },
    ];
    const edited = commit(createEditorState({ maps, view }), { ...testMap(), name: 'A2' });

    expect(isDirty(edited)).toBe(true);
    expect(isDirty(markSaved(edited))).toBe(false);

    const away = openMap(edited, 1);
    expect(mapOf(away).name).toBe('B');
    expect(mapOf(openMap(away, 0)).name).toBe('A2');
  });

  it('snaps to the grid, or to whole pixels with none', () => {
    expect([snap(13, 8), snap(12, 8), snap(13.4, 1)]).toEqual([16, 16, 13]);
  });
});

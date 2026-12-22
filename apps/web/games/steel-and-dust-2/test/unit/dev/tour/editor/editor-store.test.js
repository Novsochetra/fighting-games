import { describe, expect, it } from 'vitest';

import { createEditSession, record } from '../../../../../dev/tour/src/editor/edit-session.js';
import { keepEditor, keptEditor } from '../../../../../dev/tour/src/editor/editor-store.js';

function storage() {
  const items = new Map();

  return {
    items,
    getItem: (key) => items.get(key) ?? null,
    setItem: (key, value) => items.set(key, value),
    removeItem: (key) => items.delete(key),
  };
}

const VIEW = { mission: 0, cameraX: 120, editing: true };
const move = {
  doc: 0,
  ops: [{ op: 'set', zone: 0, list: 'fences', index: 0, path: [], value: 9 }],
  label: 'to 9',
};

describe('the editor kept in the tab', () => {
  it('keeps the steps not saved, the view and a notice, and gives them back', () => {
    const session = createEditSession([{ zones: [{ fences: [1] }] }]);
    record(session, move);
    const tab = storage();
    keepEditor(tab, { session, view: VIEW, notice: 'Saved a.js.' });

    const kept = keptEditor(tab);
    expect(kept.view).toEqual(VIEW);
    expect(kept.notice).toBe('Saved a.js.');
    expect(kept.steps[0].steps).toEqual([{ ops: move.ops, label: 'to 9' }]);
  });

  it('keeps nothing once there is nothing to come back to', () => {
    const tab = storage();
    tab.setItem('steel-and-dust-2.tour-editor', '{}');
    keepEditor(tab, { session: createEditSession([]), view: { ...VIEW, editing: false } });

    expect(tab.items.size).toBe(0);
  });

  it('gives nothing back for what is not its own', () => {
    const tab = storage();
    tab.setItem('steel-and-dust-2.tour-editor', '{not json');
    expect(keptEditor(tab)).toBeNull();
    tab.setItem('steel-and-dust-2.tour-editor', '{"steps": 3}');
    expect(keptEditor(tab)).toBeNull();
  });
});

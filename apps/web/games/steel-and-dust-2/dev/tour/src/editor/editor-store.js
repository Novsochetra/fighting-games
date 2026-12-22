import { storedSteps } from './edit-session.js';

// the edits not saved yet and where the editor was, kept in the tab: a save reloads the tour to
// play the files as written, and the edits of the other missions, and the view, come back after it
const KEY = 'steel-and-dust-2.tour-editor';

export function keepEditor(storage, { session, view, notice = '' }) {
  const steps = storedSteps(session);
  if (!steps.length && !view.editing && !notice) {
    storage.removeItem(KEY);
    return;
  }

  storage.setItem(KEY, JSON.stringify({ steps, view, notice }));
}

export function keptEditor(storage) {
  try {
    const kept = JSON.parse(storage.getItem(KEY) ?? 'null');

    return kept && Array.isArray(kept.steps) ? kept : null;
  } catch {
    return null;
  }
}

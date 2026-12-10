import { createHistory, record, redo, undo } from './history.js';

export function createEditorState({ maps, view }) {
  return {
    maps,
    current: 0,
    history: createHistory(maps[0].map),
    saved: maps.map((entry) => entry.map),
    selection: [],
    tool: null,
    frame: false,
    art: true,
    frameX: 0,
    marks: [],
    heat: false,
    grid: 8,
    view,
    status: '',
  };
}

export const mapOf = (state) => state.history.present;

export const isDirty = (state) => mapOf(state) !== state.saved[state.current];

// an edit others see only once it is let go, as a drag shows each step without recording it
export function preview(state, map) {
  return { ...state, history: { ...state.history, present: map } };
}

export function commit(state, map, from = state.history.present) {
  return { ...state, history: record({ ...state.history, present: from }, map) };
}

export const undone = (state) => ({ ...state, history: undo(state.history), selection: [] });

export const redone = (state) => ({ ...state, history: redo(state.history), selection: [] });

export function openMap(state, index) {
  const maps = state.maps.map((entry, i) =>
    i === state.current ? { ...entry, map: mapOf(state) } : entry,
  );

  return {
    ...state,
    maps,
    current: index,
    history: createHistory(maps[index].map),
    selection: [],
    tool: null,
  };
}

export function markSaved(state) {
  const saved = state.saved.map((map, i) => (i === state.current ? mapOf(state) : map));

  return { ...state, saved };
}

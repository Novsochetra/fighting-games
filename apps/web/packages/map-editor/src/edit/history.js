// a stack of whole maps, as each edit makes a new map rather than changing the last, so undo and
// redo are only a step along it
const LIMIT = 200;

export function createHistory(map) {
  return { past: [], present: map, future: [] };
}

export function record(history, map) {
  if (map === history.present) {
    return history;
  }

  return {
    past: [...history.past, history.present].slice(-LIMIT),
    present: map,
    future: [],
  };
}

export function undo(history) {
  if (history.past.length === 0) {
    return history;
  }

  return {
    past: history.past.slice(0, -1),
    present: history.past[history.past.length - 1],
    future: [history.present, ...history.future],
  };
}

export function redo(history) {
  if (history.future.length === 0) {
    return history;
  }

  return {
    past: [...history.past, history.present],
    present: history.future[0],
    future: history.future.slice(1),
  };
}

const KEPT = 'boss-lab';

function readStates(storage) {
  try {
    return JSON.parse(storage.getItem(KEPT)) ?? {};
  } catch {
    return {};
  }
}

// which scenes the user called good, or wrote a note on; the browser keeps it
export function createStates(storage) {
  const states = readStates(storage);

  return {
    of: (id) => states[id] ?? '',

    set(id, state) {
      states[id] = state;
      storage.setItem(KEPT, JSON.stringify(states));
    },
  };
}

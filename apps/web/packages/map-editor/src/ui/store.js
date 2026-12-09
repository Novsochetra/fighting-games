export function createStore(initial) {
  let state = initial;
  const listeners = new Set();

  return {
    get: () => state,

    update(change) {
      state = change(state);
      listeners.forEach((listener) => listener(state));
    },

    subscribe(listener) {
      listeners.add(listener);
    },
  };
}

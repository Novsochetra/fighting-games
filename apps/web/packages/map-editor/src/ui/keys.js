import { removeItems, removePoint } from '../edit/map-edits.js';
import { commit, mapOf, redone, undone } from '../edit/editor-state.js';

function removePicked(state) {
  const items = state.selection.filter((ref) => ref.index !== undefined);
  const point = state.selection.find((ref) => ref.point !== undefined);
  const map = point ? removePoint(mapOf(state), point) : removeItems(mapOf(state), items);

  return { ...commit(state, map), selection: [] };
}

const isTyping = (target) => ['INPUT', 'TEXTAREA', 'SELECT'].includes(target?.tagName);

const flip = (name) => (state) => ({ ...state, [name]: !state[name] });

const TOGGLES = { f: flip('frame'), h: flip('heat'), a: flip('art') };

function changeFor(event, actions) {
  const command = event.ctrlKey || event.metaKey;
  const key = event.key.toLowerCase();
  const shortcuts = {
    ...(!command && TOGGLES),
    z: command && (event.shiftKey ? redone : undone),
    y: command && redone,
    s: command && { run: actions.save },
    delete: removePicked,
    backspace: removePicked,
    escape: (state) => ({ ...state, tool: null, selection: [] }),
    p: !command && { run: actions.play },
  };

  return shortcuts[key] || null;
}

// the editor's page installs this on its window once, from its entry module
export function installKeys(window, { store, actions }) {
  window.addEventListener('keydown', (event) => {
    if (isTyping(event.target)) {
      return;
    }

    const change = changeFor(event, actions);
    if (!change) {
      return;
    }

    event.preventDefault();
    if (change.run) {
      change.run();
    } else {
      store.update(change);
    }
  });
}

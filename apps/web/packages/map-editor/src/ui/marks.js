import { clearMarks, marksOn, readMarks } from '../../../map/src/play-marks.js';
import { button } from './dom.js';

function mapIdOf(kit, state) {
  const { file } = state.maps[state.current];

  return kit.mapId ? kit.mapId({ file, index: state.current }) : file;
}

const marksOfMap = (state, kit) => marksOn(state.marks, mapIdOf(kit, state));

export const shownMarks = (state, kit) => (state.heat ? marksOfMap(state, kit) : []);

export function createMarkActions({ store, kit, storage }) {
  function loadMarks() {
    store.update((state) => ({ ...state, marks: readMarks(storage, kit.id) }));
  }

  function clearMapMarks() {
    clearMarks(storage, kit.id, mapIdOf(kit, store.get()));
    loadMarks();
  }

  return { loadMarks, clearMarks: clearMapMarks };
}

export function markButtons(document, { store, kit, actions }) {
  const state = store.get();
  const count = marksOfMap(state, kit).length;
  const toggle = button(document, `Deaths ${count} (H)`, () =>
    store.update((now) => ({ ...now, heat: !now.heat })),
  );
  toggle.classList.toggle('is-picked', state.heat);

  return state.heat && count > 0
    ? [toggle, button(document, 'Clear deaths', actions.clearMarks)]
    : [toggle];
}

// the game's test plays mark deaths from a tab of their own; the page installs this once, from its
// entry module
export function installMarks(window, { actions }) {
  window.addEventListener('storage', () => actions.loadMarks());
}

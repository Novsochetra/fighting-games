import { announceSaved, saveMap } from '../save-map.js';
import { mapOf, markSaved } from '../edit/editor-state.js';
import { createMarkActions } from './marks.js';

const PLAY_WINDOW = 'map-editor-play';

function playSpot(state, kit) {
  const left = state.frame ? state.frameX : state.view.x;

  return Math.max(0, Math.round(left + kit.screen.width / 2));
}

export function createActions({ window, store, kit, game, channel, storage }) {
  async function save() {
    const state = store.get();
    const { file } = state.maps[state.current];
    const map = mapOf(state);
    const result = await saveMap(window.fetch.bind(window), { game, file, map });
    if (!result.saved) {
      store.update((now) => ({ ...now, status: result.message }));

      return;
    }

    announceSaved(channel, { game, file });
    store.update((now) => ({ ...markSaved(now), status: `Saved ${file}.` }));
  }

  // the game opens in a tab of its own, the same one each time, as the editor's saves reload it
  function play() {
    const state = store.get();
    const { file } = state.maps[state.current];
    const address = kit.playAddress({ file, index: state.current }, playSpot(state, kit));

    window.open(address, PLAY_WINDOW);
  }

  return { save, play, ...createMarkActions({ store, kit, storage }) };
}

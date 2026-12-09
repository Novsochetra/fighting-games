import { addMark } from '../../map/src/play-marks.js';
import { LIVE_CHANNEL, onMapSaved } from './live.js';

const START_PARAM = 'map-start';

export function readMapStart(search) {
  const value = new URLSearchParams(search).get(START_PARAM);
  const [map, x] = (value ?? '').split(':').map(Number);

  return value && Number.isInteger(map) && Number.isFinite(x) ? { map, x } : null;
}

export function mapStartAddress(href, { map, x }) {
  const address = new URL(href);
  address.searchParams.set(START_PARAM, `${map}:${Math.round(x)}`);

  return address.href;
}

// the map editor opens a game at a spot of one of its maps (?map-start=map:x); each time it saves
// one of the game's maps the page loads again, the maps with it, where the hero stands now
export function installPlayStart(window, { game, spotNow }) {
  const start = readMapStart(window.location.search);
  if (!start || !window.BroadcastChannel) {
    return start;
  }

  onMapSaved(new window.BroadcastChannel(LIVE_CHANNEL), game, () => {
    window.location.replace(mapStartAddress(window.location.href, spotNow()));
  });

  return start;
}

// where heroes die in a play started from the editor, for its heat map of each map
export const testPlayPorts = (storage, game) => ({
  markDeath: ({ map, x, y }) => addMark(storage, game, { map, kind: 'death', x, y }),
});

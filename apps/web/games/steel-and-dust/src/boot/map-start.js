import { LIVE_CHANNEL, onMapSaved } from '../../../../packages/map-editor/src/live.js';
import { addMark } from '../../../../packages/map/src/play-marks.js';

const START_PARAM = 'map-start';

export function readMapStart(search) {
  const value = new URLSearchParams(search).get(START_PARAM);
  const [mission, x] = (value ?? '').split(':').map(Number);

  return value && Number.isInteger(mission) && Number.isFinite(x) ? { mission, x } : null;
}

export function mapStartAddress(href, game) {
  const address = new URL(href);
  address.searchParams.set(START_PARAM, `${game.missionIndex}:${Math.round(game.player.x)}`);

  return address.href;
}

// the map editor opens the game at a spot of a road (?map-start=mission:x); each time it saves one
// of the game's maps the page loads again, the maps with it, where the hero stands
export function installMapStart(window, game) {
  const start = readMapStart(window.location.search);
  if (!start || !window.BroadcastChannel) {
    return start;
  }

  onMapSaved(new window.BroadcastChannel(LIVE_CHANNEL), 'steel-and-dust', () => {
    window.location.replace(mapStartAddress(window.location.href, game));
  });

  return start;
}

// where heroes die in a test play, for the map editor's heat map of each road
export const testPlayPorts = (storage) => ({
  markDeath: ({ mission, x, y }) =>
    addMark(storage, 'steel-and-dust', { map: mission, kind: 'death', x, y }),
});

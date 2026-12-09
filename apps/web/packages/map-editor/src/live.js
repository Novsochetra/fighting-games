export const LIVE_CHANNEL = 'arcade-map-editor';

export const MAP_SAVED = 'map-saved';

// a game open beside the editor hears each save of one of its maps, to load it again where it was
export function onMapSaved(channel, game, callback) {
  channel.addEventListener('message', ({ data }) => {
    if (data?.type === MAP_SAVED && data.game === game) {
      callback(data.file);
    }
  });
}

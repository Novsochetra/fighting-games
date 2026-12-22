import { liveUrlFor } from '../../host/src/live-url.js';
import { startPadHost } from './pad-host.js';
import { createPhonePads, withPhonePads } from './virtual-pads.js';

// what a game holds for phones: `navigator` reads them with its own pads from the start, and the
// room opens only when the player asks for it (`open`), again after it closed
export function createPhoneHost({ window, game, padPage, productionUrl }) {
  const pads = createPhonePads();
  const room = { host: null, state: null, listeners: new Set() };

  function changed(state) {
    room.state = state;
    room.listeners.forEach((listener) => listener(state));
  }

  function open(listener) {
    room.listeners.add(listener);
    if (!room.host || room.state?.status === 'closed') {
      room.host = startPadHost({
        pads,
        liveUrl: liveUrlFor(window.location, productionUrl),
        game,
        padPath: new URL(padPage, window.location.href).pathname,
        WebSocket: window.WebSocket,
        RTCPeerConnection: window.RTCPeerConnection,
        onChange: changed,
      });
    }

    return room.state;
  }

  return {
    navigator: withPhonePads(window.navigator, pads),
    open,
    stopListening: (listener) => room.listeners.delete(listener),
    phoneCount: () => pads.size(),
  };
}

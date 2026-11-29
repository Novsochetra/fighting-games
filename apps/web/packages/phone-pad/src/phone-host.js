import { startPadHost } from './pad-host.js';
import { createPhonePads, withPhonePads } from './virtual-pads.js';

const DEV_LIVE_PORT = 8766;

// a page served over plain http is the dev server on a Mac, whose live service (`npm run live`)
// answers on the same host, so a phone on the Wi-Fi reaches both by the Mac's address
export function liveUrlFor(location, productionUrl) {
  return location.protocol === 'http:'
    ? `http://${location.hostname}:${DEV_LIVE_PORT}`
    : productionUrl;
}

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

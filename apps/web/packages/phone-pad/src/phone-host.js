import { liveUrlFor } from '../../host/src/live-url.js';
import { startPadHost } from './pad-host.js';
import { createPhonePads, phonePadId, withPhonePads } from './virtual-pads.js';

// what a game holds for phones: `navigator` reads them with its own pads from the start, and the
// room opens only when the player asks for it (`open`), again after it closed. A game with
// more than one player hears a phone join (`onJoin`) and the player it asks to be (`onSeat`), and says
// which one it is (`seatOf`, 0 for none), each by the id of the phone's pad
export function createPhoneHost({ window, game, padPage, productionUrl }) {
  const pads = createPhonePads();
  const room = { host: null, state: null, listeners: new Set() };
  const phones = {
    navigator: withPhonePads(window.navigator, pads),
    onJoin() {},
    onSeat() {},
    seatOf: () => 0,
  };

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
        onJoin: (slot) => phones.onJoin(phonePadId(slot)),
        onSeat: (slot, seat) => phones.onSeat(phonePadId(slot), seat),
        seatOf: (slot) => phones.seatOf(phonePadId(slot)),
      });
    }

    return room.state;
  }

  return Object.assign(phones, {
    open,
    stopListening: (listener) => room.listeners.delete(listener),
    phoneCount: () => pads.size(),
    tellSeats: () => room.host?.tellSeats(),
  });
}

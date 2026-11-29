import { answerDirectLink } from './direct-link.js';
import { readPadMessage } from './pad-message.js';
import { openRelay, padSocketUrl } from './relay.js';
import { createPhonePads } from './virtual-pads.js';

// a direct link to one phone, whose pads it gives to `take`
function linkFor({ slot, phone, RTCPeerConnection, signal, take, changed }) {
  const goes = (way) => () => {
    phone.way = way;
    changed();
  };

  return answerDirectLink({
    RTCPeerConnection,
    signal: (data) => signal(slot, data),

    onMessage: (text) => {
      const message = readPadMessage(text);
      if (message) {
        take(slot, message);
      }
    },

    onOpen: goes('direct'),
    onClose: goes('relay'),
  });
}

// the phones of one room, each a pad the game reads, over a direct link where one opens, else the
// relay. A pad comes on both after a link opens or closes, so only a newer count is taken
function createPhoneList({ pads, RTCPeerConnection, signal, changed }) {
  const phones = new Map();

  function take(slot, { held, seq }) {
    const phone = phones.get(slot);
    if (phone && seq > phone.seq) {
      phone.seq = seq;
      pads.set(slot, held);
    }
  }

  function add(slot) {
    const phone = { seq: -1, way: 'relay', link: null };
    phone.link = RTCPeerConnection
      ? linkFor({ slot, phone, RTCPeerConnection, signal, take, changed })
      : null;
    phones.set(slot, phone);
    pads.set(slot, 0);
  }

  function drop(slot) {
    phones.get(slot)?.link?.close();
    phones.delete(slot);
    pads.drop(slot);
  }

  return {
    add,
    drop,
    take,
    signal: (slot, data) => phones.get(slot)?.link?.handle(data),
    dropAll: () => [...phones.keys()].forEach(drop),
    list: () => [...phones].map(([slot, phone]) => ({ slot, way: phone.way })),
  };
}

function hostHandlers(state, phones) {
  return {
    room: ({ code, link, qr }) => {
      state.status = 'open';
      state.room = { code, link, qr };
    },

    phone: ({ slot, on }) => (on ? phones.add(slot) : phones.drop(slot)),
    pad: (message) => phones.take(message.slot, message),
    signal: ({ slot, data }) => phones.signal(slot, data),
  };
}

// a game opens a room for phones: `onChange` hears its code, its QR code and the phones in it, and
// `pads` are the phones as gamepads (withPhonePads)
export function startPadHost({
  pads = createPhonePads(),
  liveUrl,
  game,
  padPath,
  WebSocket,
  RTCPeerConnection,
  onChange,
}) {
  const state = { status: 'opening', reason: '', room: null, phones: [] };
  const changed = () => onChange({ ...state, phones: phones.list() });
  const phones = createPhoneList({
    pads,
    RTCPeerConnection,
    signal: (slot, data) => relay.send({ type: 'signal', slot, data }),
    changed,
  });
  const handlers = hostHandlers(state, phones);

  const relay = openRelay({
    WebSocket,
    url: padSocketUrl(liveUrl, { role: 'host', game, pad: padPath }),

    onMessage: (message) => {
      if (Object.prototype.hasOwnProperty.call(handlers, message.type)) {
        handlers[message.type](message);
      }

      if (message.type === 'room' || message.type === 'phone') {
        changed();
      }
    },

    onClose: (reason) => {
      phones.dropAll();
      Object.assign(state, { status: 'closed', reason });
      changed();
    },
  });

  return { pads, close: () => relay.close() };
}

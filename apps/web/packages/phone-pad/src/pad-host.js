import { answerDirectLink } from './direct-link.js';
import { createLagMeter } from './lag.js';
import { readPadMessage, readTime } from './pad-message.js';
import { openRelay, padSocketUrl } from './relay.js';
import { createPhonePads } from './virtual-pads.js';

// twice a second is enough to see a hitch, and a ping is a few bytes
const PING_MS = 500;

function linkFor({ slot, phone, RTCPeerConnection, signal, take, changed, now }) {
  const goes = (way) => () => {
    phone.way = way;
    phone.lag.clear();
    changed();
  };

  return answerDirectLink({
    RTCPeerConnection,
    signal: (data) => signal(slot, data),

    onMessage: (text) => {
      const message = readPadMessage(text);
      const pong = message ? null : readTime(text, 'pong');
      if (message) {
        take(slot, message);
      } else if (pong !== null) {
        phone.lag.heard(pong, now());
        changed();
      }
    },

    onOpen: goes('direct'),
    onClose: goes('relay'),
  });
}

function pingAll(phones, now) {
  for (const { link } of phones.values()) {
    if (link?.isOpen()) {
      link.send(JSON.stringify({ ping: now() }));
    }
  }
}

const listOf = (phones) =>
  [...phones].map(([slot, { way, lag }]) => ({
    slot,
    way,
    lag: way === 'direct' ? lag.reading() : null,
  }));

// the phones of one room, each a pad the game reads, over a direct link where one opens, else the
// relay. A pad comes on both after a link opens or closes, so only a newer count is taken
function createPhoneList({ pads, RTCPeerConnection, signal, changed, now }) {
  const phones = new Map();

  function take(slot, { held, seq }) {
    const phone = phones.get(slot);
    if (phone && seq > phone.seq) {
      phone.seq = seq;
      pads.set(slot, held);
    }
  }

  function add(slot) {
    const phone = { seq: -1, way: 'relay', link: null, lag: createLagMeter() };
    const linkOptions = { slot, phone, RTCPeerConnection, signal, take, changed, now };
    phone.link = RTCPeerConnection ? linkFor(linkOptions) : null;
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
    ping: () => pingAll(phones, now),
    signal: (slot, data) => phones.get(slot)?.link?.handle(data),
    dropAll: () => [...phones.keys()].forEach(drop),
    list: () => listOf(phones),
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

function relayHandlers({ state, phones, changed, stopPinging }) {
  const handlers = hostHandlers(state, phones);

  return {
    onMessage: (message) => {
      if (Object.prototype.hasOwnProperty.call(handlers, message.type)) {
        handlers[message.type](message);
      }

      if (message.type === 'room' || message.type === 'phone') {
        changed();
      }
    },

    onClose: (reason) => {
      stopPinging();
      phones.dropAll();
      Object.assign(state, { status: 'closed', reason });
      changed();
    },
  };
}

// a game opens a room for phones: `onChange` hears its code, its QR code and the phones in it with
// the lag of each direct link, and `pads` are the phones as gamepads (withPhonePads)
export function startPadHost({
  pads = createPhonePads(),
  now = () => performance.now(),
  ...options
}) {
  const { liveUrl, game, padPath, WebSocket, RTCPeerConnection, onChange } = options;
  const state = { status: 'opening', reason: '', room: null, phones: [] };
  const changed = () => onChange({ ...state, phones: phones.list() });
  const phones = createPhoneList({
    pads,
    RTCPeerConnection,
    signal: (slot, data) => relay.send({ type: 'signal', slot, data }),
    changed,
    now,
  });

  const pinging = setInterval(phones.ping, options.pingMs ?? PING_MS);
  const stopPinging = () => clearInterval(pinging);

  const relay = openRelay({
    WebSocket,
    url: padSocketUrl(liveUrl, { role: 'host', game, pad: padPath }),
    ...relayHandlers({ state, phones, changed, stopPinging }),
  });

  return { pads, close: () => relay.close() };
}

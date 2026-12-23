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
    slots: () => [...phones.keys()],
    list: () => listOf(phones),
  };
}

// a phone that came back to its slot is told the player it was, so it need not ask again
function hostHandlers({ state, phones, onJoin, onSeat, tellSeat }) {
  function came(slot) {
    phones.add(slot);
    onJoin?.(slot);
    tellSeat(slot);
  }

  return {
    room: ({ code, link, qr }) => {
      state.status = 'open';
      state.room = { code, link, qr };
    },

    phone: ({ slot, on }) => (on ? came(slot) : phones.drop(slot)),
    pad: (message) => phones.take(message.slot, message),
    signal: ({ slot, data }) => phones.signal(slot, data),
    seat: ({ slot, seat }) => onSeat?.(slot, seat),
  };
}

function relayHandlers({ state, phones, changed, stopPinging, ...seats }) {
  const handlers = hostHandlers({ state, phones, ...seats });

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
// the lag of each direct link, and `pads` are the phones as gamepads (withPhonePads). The game may
// seat a phone as it joins (`onJoin`), a phone may ask to be a player (`onSeat`), and the game says
// which player each is, 0 for none (`seatOf`), as it joins and on `tellSeats`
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

  const seatOf = options.seatOf ?? (() => 0);
  const tellSeat = (slot) => relay.send({ type: 'seat', slot, seat: seatOf(slot) });

  const pinging = setInterval(phones.ping, options.pingMs ?? PING_MS);
  const stopPinging = () => clearInterval(pinging);

  const { onJoin, onSeat } = options;
  const relay = openRelay({
    WebSocket,
    url: padSocketUrl(liveUrl, { role: 'host', game, pad: padPath }),
    ...relayHandlers({ state, phones, changed, stopPinging, tellSeat, onJoin, onSeat }),
  });

  return {
    pads,
    tellSeats: () => phones.slots().forEach(tellSeat),
    close: () => relay.close(),
  };
}

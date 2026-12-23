import { withButton } from './buttons.js';
import { offerDirectLink } from './direct-link.js';
import { readTime } from './pad-message.js';
import { openRelay, padSocketUrl } from './relay.js';

// a direct link drops a message now and then rather than be late, so the phone says what it holds
// again and again while that link is open
const RESEND_MS = 100;

// a link that opens or closes takes the pad as it is now, so nothing held is lost on the way
const linkWatch = (state, sender, onChange) => (way) => () => {
  onChange(Object.assign(state, { way }));
  sender.send();
};

function createSender(relay) {
  const sender = { mask: 0, seq: 0, link: null };

  sender.send = () => {
    sender.seq += 1;
    const message = { held: sender.mask, seq: sender.seq };
    if (sender.link?.isOpen()) {
      sender.link.send(JSON.stringify(message));
    } else {
      relay.send({ type: 'pad', ...message });
    }
  };

  sender.holdMask = (mask) => {
    if (mask !== sender.mask) {
      sender.mask = mask;
      sender.send();
    }
  };
  sender.hold = (name, on) => sender.holdMask(withButton(sender.mask, name, on));
  sender.releaseAll = () => sender.holdMask(0);

  return sender;
}

// the game times the direct link by a ping, which goes straight back as it came
function echoPing(sender, text) {
  const ping = readTime(text, 'ping');
  if (ping !== null) {
    sender.link?.send(JSON.stringify({ pong: ping }));
  }
}

function linkDirect({ RTCPeerConnection, relay, sender, goes }) {
  return offerDirectLink({
    RTCPeerConnection,
    signal: (data) => relay.send({ type: 'signal', data }),
    onMessage: (text) => echoPing(sender, text),
    onOpen: goes('direct'),
    onClose: goes('relay'),
  });
}

// a phone opened by a game's QR code finds the room's code in its address
export const padCodeOf = (location) => new URL(location.href).searchParams.get('code') ?? '';

// shown at once, as a live service from before seats passes no answer back; the game's own answer wins
const seatAsker = (state, relay, onChange) => (seat) => {
  relay.send({ type: 'seat', seat });
  onChange(Object.assign(state, { seat }));
};

// a phone joins a game's room by its code and sends the buttons held on it: `onChange` hears its
// slot, the player it is (`seat`, 0 for none and null until the game says), the way its presses
// go (the relay or a direct link) and, once closed, the word why
export function startPhonePad({ liveUrl, game, code, WebSocket, RTCPeerConnection, onChange }) {
  const state = { status: 'joining', slot: 0, seat: null, way: 'relay', reason: '' };
  const relay = openRelay({
    WebSocket,
    url: padSocketUrl(liveUrl, { role: 'phone', game, code }),
    onMessage: (message) => heard(message),
    onClose: (reason) => closed(reason),
  });
  const sender = createSender(relay);
  const resend = setInterval(() => sender.link?.isOpen() && sender.send(), RESEND_MS);

  function heard(message) {
    if (message.type === 'joined') {
      onChange(Object.assign(state, { status: 'playing', slot: message.slot }));
      sender.link = RTCPeerConnection
        ? linkDirect({ RTCPeerConnection, relay, sender, goes: linkWatch(state, sender, onChange) })
        : null;
    } else if (message.type === 'signal') {
      sender.link?.handle(message.data);
    } else if (message.type === 'seat') {
      onChange(Object.assign(state, { seat: message.seat }));
    }
  }

  function closed(reason) {
    clearInterval(resend);
    sender.link?.close();
    onChange(Object.assign(state, { status: 'closed', reason }));
  }

  return {
    askSeat: seatAsker(state, relay, onChange),
    set: (name, on) => sender.hold(name, on),
    releaseAll: () => sender.releaseAll(),
    close: () => relay.close(),
  };
}

import { createRateLimiter } from '@arcade/server/src/security/rate-limit.js';
import { padLink, qrImageOf } from './pad-link.js';
import { readHostMessage, readPhoneMessage } from './pad-messages.js';

// a thumb on a pad changes it a few times a second; this is far past any thumb
const MESSAGES_PER_WINDOW = 300;
const WINDOW_MS = 10_000;

// the word in the close is all a page is told; each game turns it into its own words
const CLOSE_CODES = { 'no-room': 4404, full: 4409, 'slow-down': 4429, closed: 4000 };

export function closeWith(socket, reason) {
  socket.close(CLOSE_CODES[reason] ?? 4000, reason);
}

export function sendTo(socket, message) {
  if (socket.readyState === socket.OPEN) {
    socket.send(JSON.stringify(message));
  }
}

function onMessages(socket, { read, handle, now }) {
  const allow = createRateLimiter({ limit: MESSAGES_PER_WINDOW, windowMs: WINDOW_MS, now });

  socket.on('message', (raw) => {
    if (!allow('socket')) {
      closeWith(socket, 'slow-down');
      return;
    }

    const message = read(raw);
    if (message) {
      handle(message);
    }
  });
}

export function attachHost(socket, { rooms, ask, origin, now }) {
  const room = rooms.open({ game: ask.game, host: socket });
  const link = padLink({ origin, padPath: ask.pad, code: room.code });
  sendTo(socket, { type: 'room', code: room.code, link, qr: qrImageOf(link) });

  onMessages(socket, {
    read: readHostMessage,

    handle: (message) => {
      const phone = room.phones.get(message.slot);
      if (phone) {
        sendTo(phone, { type: 'signal', data: message.data });
      }
    },

    now,
  });

  socket.on('close', () => {
    rooms.close(room);
    for (const phone of room.phones.values()) {
      closeWith(phone, 'closed');
    }
  });
}

export function attachPhone(socket, { rooms, ask, now }) {
  const joined = rooms.join({ game: ask.game, code: ask.code, phone: socket });
  if (joined.reason) {
    closeWith(socket, joined.reason);
    return;
  }

  const { room, slot } = joined;
  sendTo(socket, { type: 'joined', slot });
  sendTo(room.host, { type: 'phone', slot, on: true });

  onMessages(socket, {
    read: readPhoneMessage,
    handle: (message) => sendTo(room.host, { ...message, slot }),
    now,
  });

  socket.on('close', () => {
    rooms.leave(room, slot);
    sendTo(room.host, { type: 'phone', slot, on: false });
  });
}

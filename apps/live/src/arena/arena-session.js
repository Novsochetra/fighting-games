import { createRateLimiter } from '@arcade/server/src/security/rate-limit.js';
import { closeWith, sendTo } from '../sockets/talk.js';
import { admit } from './arena-admit.js';
import { FLIGHT_ACTIONS } from './arena-flight-actions.js';
import { LOBBY_ACTIONS } from './arena-lobby-actions.js';
import { readArenaMessage } from './arena-messages.js';
import { ownsPilot } from './arena-seats.js';
import { roomView, tellRoom } from './arena-tell.js';

const ACTIONS = { ...LOBBY_ACTIONS, ...FLIGHT_ACTIONS };
const WINDOW_MS = 3000;
const MESSAGES_PER_WINDOW = 180;

function listen(socket, { room, seat, now }) {
  const allow = createRateLimiter({ limit: MESSAGES_PER_WINDOW, windowMs: WINDOW_MS, now });

  socket.on('message', (raw) => {
    if (socket.readyState !== socket.OPEN) {
      return;
    }

    const message = readArenaMessage(raw);
    // the maker also speaks for the bots, so each pilot a socket flies has an allowance of its own
    const speaker = message && ownsPilot(room, seat, message.id) ? message.id : seat.id;
    if (!allow(speaker)) {
      closeWith(socket, 'slow-down');
      return;
    }

    room.heardAt = now();
    if (message) {
      ACTIONS[message.type]({ room, seat, now: now() }, message);
    }
  });
}

export function attachPilot(socket, { rooms, ask, now }) {
  const { room, seat, reason } = admit(rooms, { ask, socket, now: now() });
  if (reason) {
    closeWith(socket, reason);
    return;
  }

  const welcome = { type: 'welcome', code: room.code, you: seat.id, now: now() };
  sendTo(socket, { ...welcome, room: roomView(room) });
  tellRoom(room, now(), seat);
  listen(socket, { room, seat, now });

  socket.on('close', () => {
    rooms.leave(room, seat);
    tellRoom(room, now());
  });
}

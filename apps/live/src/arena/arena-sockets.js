import { createDoor, refusalOf } from '../sockets/doors.js';
import { closeWith } from '../sockets/talk.js';
import { attachPilot } from './arena-session.js';

export const ARENA_PATH = '/api/arena';
// no page asks for it: it is the name a call that may open a room is guarded under
export const ARENA_OPEN_PATH = '/api/arena/open';

const MAX_MESSAGE_BYTES = 1024;
const SOCKETS_PER_ADDRESS = 4;
const ROLES = ['make', 'join', 'quick'];

function readLook(text) {
  const look = Number(text);

  return Number.isInteger(look) && look >= 0 && look <= 15 ? look : 0;
}

export function readArenaAsk(searchParams, games) {
  const game = searchParams.get('game');
  const role = searchParams.get('role');
  if (!games.includes(game) || !ROLES.includes(role)) {
    return null;
  }

  return {
    game,
    role,
    code: searchParams.get('code'),
    name: searchParams.get('name'),
    look: readLook(searchParams.get('look')),
  };
}

function createSocketCount() {
  const open = new Map();

  return {
    take(address) {
      const count = open.get(address) ?? 0;
      if (count >= SOCKETS_PER_ADDRESS) {
        return false;
      }

      open.set(address, count + 1);

      return true;
    },

    give(address) {
      const count = open.get(address) - 1;
      if (count > 0) {
        open.set(address, count);
      } else {
        open.delete(address);
      }
    },
  };
}

export function createArenaDoor({ live, rooms, ticker, now }) {
  const sockets = createSocketCount();

  function enter(socket, { ask, address }) {
    if (!sockets.take(address)) {
      closeWith(socket, 'slow-down');
      return;
    }

    socket.on('close', () => sockets.give(address));
    attachPilot(socket, { rooms, ask, now });
    ticker.wake();
  }

  function knock(request, searchParams) {
    const ask = readArenaAsk(searchParams, live.games);
    const callPath = ask?.role === 'join' ? ARENA_PATH : ARENA_OPEN_PATH;
    const refusal = refusalOf({ request, ask, live, callPath });
    if (refusal) {
      return { refusal };
    }

    const address = live.addressOf(request);

    return { attach: (socket) => enter(socket, { ask, address }) };
  }

  return createDoor({ maxPayload: MAX_MESSAGE_BYTES, knock });
}

import { normalizeCode } from '../parties/codes.js';
import { createDoor, refusalOf } from '../sockets/doors.js';
import { originOnLan } from './lan-address.js';
import { isPadPath } from './pad-link.js';
import { attachHost, attachPhone } from './pad-sessions.js';

export const PAD_PATH = '/api/pad';
export const OPEN_PATH = '/api/pad/open';

// an offer to open a direct link is a few KB; nothing a pad says needs more
const MAX_MESSAGE_BYTES = 16 * 1024;

function readCode(code) {
  try {
    return normalizeCode(code);
  } catch {
    return null;
  }
}

export function readPadAsk(searchParams, games) {
  const game = searchParams.get('game');
  if (!games.includes(game)) {
    return null;
  }

  const role = searchParams.get('role');
  const pad = searchParams.get('pad');
  if (role === 'host') {
    return isPadPath(pad) ? { role, game, pad } : null;
  }

  const code = role === 'phone' && readCode(searchParams.get('code'));

  return code ? { role, game, code } : null;
}

export function createPadDoor({ live, rooms, now }) {
  function knock(request, searchParams) {
    const ask = readPadAsk(searchParams, live.games);
    const callPath = ask?.role === 'host' ? OPEN_PATH : PAD_PATH;
    const refusal = refusalOf({ request, ask, live, callPath });
    if (refusal) {
      return { refusal };
    }

    return {
      attach(padSocket) {
        const origin = originOnLan(request.headers.origin, live.lanAddress);
        const context = { rooms, ask, origin, now };
        (ask.role === 'host' ? attachHost : attachPhone)(padSocket, context);
      },
    };
  }

  return createDoor({ maxPayload: MAX_MESSAGE_BYTES, knock });
}

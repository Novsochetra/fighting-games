import { WebSocketServer } from 'ws';
import { normalizeCode } from '../parties/codes.js';
import { originOnLan } from './lan-address.js';
import { isPadPath } from './pad-link.js';
import { attachHost, attachPhone } from './pad-sessions.js';

export const PAD_PATH = '/api/pad';
export const OPEN_PATH = '/api/pad/open';

// an offer to open a direct link is a few KB; nothing a pad says needs more
const MAX_MESSAGE_BYTES = 16 * 1024;
const HEARTBEAT_MS = 30_000;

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

// a browser always names the page that opens a socket, so one with no origin is refused
function refusalOf({ request, ask, live }) {
  if (!ask) {
    return '400 Bad Request';
  }

  if (!live.origins.includes(request.headers.origin)) {
    return '403 Forbidden';
  }

  const asked = ask.role === 'host' ? OPEN_PATH : PAD_PATH;

  return live.allowCall(request, asked) ? null : '429 Too Many Requests';
}

function refuse(socket, status) {
  socket.end(`HTTP/1.1 ${status}\r\nConnection: close\r\nContent-Length: 0\r\n\r\n`);
}

// a phone that sleeps or walks off Wi-Fi never says goodbye: one that misses a ping is let go
function startHeartbeat(sockets) {
  const beat = setInterval(() => {
    for (const socket of sockets.clients) {
      if (socket.missedPing) {
        socket.terminate();
      } else {
        socket.missedPing = true;
        socket.ping();
      }
    }
  }, HEARTBEAT_MS);
  beat.unref();

  return beat;
}

export function installPadSockets(server, { live, rooms, now }) {
  const sockets = new WebSocketServer({ noServer: true, maxPayload: MAX_MESSAGE_BYTES });
  sockets.on('connection', (socket) => socket.on('pong', () => (socket.missedPing = false)));

  server.on('upgrade', (request, socket, head) => {
    const { pathname, searchParams } = new URL(request.url ?? '/', 'http://live');
    const ask = pathname === PAD_PATH ? readPadAsk(searchParams, live.games) : null;
    const refusal = pathname === PAD_PATH ? refusalOf({ request, ask, live }) : '404 Not Found';
    if (refusal) {
      refuse(socket, refusal);
      return;
    }

    sockets.handleUpgrade(request, socket, head, (padSocket) => {
      sockets.emit('connection', padSocket);
      const origin = originOnLan(request.headers.origin, live.lanAddress);
      const context = { rooms, ask, origin, now };
      (ask.role === 'host' ? attachHost : attachPhone)(padSocket, context);
    });
  });

  const beat = startHeartbeat(sockets);
  server.on('close', () => clearInterval(beat));

  return sockets;
}

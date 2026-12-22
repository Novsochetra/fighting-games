import { WebSocketServer } from 'ws';

const HEARTBEAT_MS = 30_000;

function refuse(socket, status) {
  socket.on('error', () => socket.destroy());
  socket.end(`HTTP/1.1 ${status}\r\nConnection: close\r\nContent-Length: 0\r\n\r\n`);
}

// a browser always names the page that opens a socket, so one with no origin is refused
export function refusalOf({ request, ask, live, callPath }) {
  if (!ask) {
    return '400 Bad Request';
  }

  if (!live.origins.includes(request.headers.origin)) {
    return '403 Forbidden';
  }

  return live.allowCall(request, callPath) ? null : '429 Too Many Requests';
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

export function createDoor({ maxPayload, knock }) {
  const sockets = new WebSocketServer({ noServer: true, maxPayload });
  sockets.on('connection', (socket) => {
    socket.on('pong', () => (socket.missedPing = false));
    // ws reports a broken or oversized frame as an error, which unheard would stop the service
    socket.on('error', () => {});
  });

  return { sockets, knock };
}

export function installDoors(server, doors) {
  server.on('upgrade', (request, socket, head) => {
    const { pathname, searchParams } = new URL(request.url ?? '/', 'http://live');
    const door = doors[pathname];
    const answer = door?.knock(request, searchParams) ?? { refusal: '404 Not Found' };
    if (answer.refusal) {
      refuse(socket, answer.refusal);
      return;
    }

    door.sockets.handleUpgrade(request, socket, head, (opened) => {
      door.sockets.emit('connection', opened);
      answer.attach(opened);
    });
  });

  const beats = Object.values(doors).map((door) => startHeartbeat(door.sockets));
  server.on('close', () => beats.forEach(clearInterval));
}

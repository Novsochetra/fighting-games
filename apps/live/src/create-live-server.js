import http from 'node:http';
import { sendServerError } from '@arcade/server/src/http-responses.js';
import { clientAddressOf, createRateLimiter } from '@arcade/server/src/security/rate-limit.js';
import { createArena } from './arena/arena.js';
import { ARENA_OPEN_PATH, ARENA_PATH } from './arena/arena-sockets.js';
import { answer } from './http/answer.js';
import { createPartyBook } from './parties/party-book.js';
import { createPadRooms } from './pads/pad-rooms.js';
import { createPadDoor, OPEN_PATH, PAD_PATH } from './pads/pad-sockets.js';
import { createPartyRoutes } from './routes/party-routes.js';
import { createVoiceRoutes } from './routes/voice-routes.js';
import { installDoors } from './sockets/doors.js';
import { createVoiceRooms } from './voice/voice-rooms.js';

const SWEEP_MS = 60_000;

// a game opening a pad room or an arena match counts as making a party
const MAKING_PATHS = new Set(['/api/party/make', OPEN_PATH, ARENA_OPEN_PATH]);

function createCallGuard({ addressOf, now }) {
  const anyCall = createRateLimiter({ limit: 40, windowMs: 10_000, now });
  const making = createRateLimiter({ limit: 6, windowMs: 60_000, now });

  return function allowCall(request, pathname) {
    const address = addressOf(request);

    return anyCall(address) && (!MAKING_PATHS.has(pathname) || making(address));
  };
}

function answerWith(live, logError) {
  return function onRequest(request, response) {
    answer({ request, response, live }).catch((error) => {
      logError(error);
      if (response.headersSent) {
        response.destroy();
      } else {
        sendServerError(response);
      }
    });
  };
}

export function createLiveServer({
  config,
  roomService,
  now = Date.now,
  logError = console.error,
}) {
  const book = createPartyBook({ now });
  const padRooms = createPadRooms();
  const addressOf = (request) => clientAddressOf(request, { trustProxy: config.trustProxy });
  const voice = { ...config.voice, rooms: createVoiceRooms(roomService) };
  const shared = { book, voice, games: config.games };
  const live = {
    origins: config.origins,
    routes: { ...createPartyRoutes(shared), ...createVoiceRoutes(shared) },
    allowCall: createCallGuard({ addressOf, now }),
    addressOf,
    games: config.games,
    lanAddress: config.lanAddress ?? null,
    partyCount: book.size,
    padRoomCount: padRooms.size,
  };
  const arena = createArena({ live, now });
  live.reads = arena.reads;

  const server = http.createServer(answerWith(live, logError));

  installDoors(server, {
    [PAD_PATH]: createPadDoor({ live, rooms: padRooms, now }),
    [ARENA_PATH]: arena.door,
  });
  server.on('close', arena.stop);

  const sweeper = setInterval(book.sweep, SWEEP_MS);
  sweeper.unref();
  server.on('close', () => clearInterval(sweeper));

  return server;
}

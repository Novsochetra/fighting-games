import { createArenaReads } from '../routes/arena-routes.js';
import { createArenaRooms } from './arena-rooms.js';
import { createArenaDoor } from './arena-sockets.js';
import { createTicker } from './arena-ticker.js';

export function createArena({ live, now }) {
  const rooms = createArenaRooms();
  const ticker = createTicker({ rooms, now });

  return {
    door: createArenaDoor({ live, rooms, ticker, now }),
    reads: createArenaReads({ rooms, games: live.games }),
    stop: ticker.stop,
  };
}

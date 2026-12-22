import { closeWith } from '../sockets/talk.js';
import { startNextMatch } from './arena-match.js';
import { endMatch, sendSkies, tellRoom } from './arena-tell.js';

const TICK_MS = 50;
const IDLE_LOBBY_MS = 20 * 60_000;

function startEvery(ms, run) {
  const timer = setInterval(run, ms);
  timer.unref();

  return () => clearInterval(timer);
}

const TICKS = {
  flying(room, now) {
    if (now >= room.endsAt) {
      endMatch(room, now);
    } else {
      sendSkies(room, now);
    }
  },

  over(room, now) {
    if (room.nextAt !== null && now >= room.nextAt) {
      startNextMatch(room, now);
      tellRoom(room, now);
    }
  },

  lobby(room, now, rooms) {
    if (now - room.heardAt >= IDLE_LOBBY_MS) {
      rooms.close(room);
      for (const seat of room.seats.values()) {
        closeWith(seat.socket, 'closed');
      }
    }
  },
};

export function createTicker({ rooms, now }) {
  let stopClock = null;

  function stop() {
    stopClock?.();
    stopClock = null;
  }

  function beat() {
    for (const room of rooms.all()) {
      TICKS[room.phase](room, now(), rooms);
    }

    if (rooms.size() === 0) {
      stop();
    }
  }

  function wake() {
    stopClock ??= startEvery(TICK_MS, beat);
  }

  return { wake, stop };
}

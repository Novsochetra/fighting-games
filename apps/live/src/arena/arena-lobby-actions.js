import { backToLobby, startMatch } from './arena-match.js';
import { syncSeats } from './arena-seats.js';
import { tellRoom } from './arena-tell.js';

const isMakerIn = (room, seat, phase) => seat.id === room.makerId && room.phase === phase;

export const LOBBY_ACTIONS = {
  look({ room, seat, now }, { look }) {
    seat.look = look;
    tellRoom(room, now);
  },

  ready({ room, seat, now }, { ready }) {
    if (room.phase === 'lobby') {
      seat.ready = ready;
      tellRoom(room, now);
    }
  },

  set({ room, seat, now }, { settings }) {
    if (isMakerIn(room, seat, 'lobby')) {
      Object.assign(room.settings, settings);
      syncSeats(room);
      tellRoom(room, now);
    }
  },

  start({ room, seat, now }) {
    if (isMakerIn(room, seat, 'lobby')) {
      startMatch(room, now);
      tellRoom(room, now);
    }
  },

  again({ room, seat, now }) {
    if (!room.open && isMakerIn(room, seat, 'over')) {
      backToLobby(room);
      tellRoom(room, now);
    }
  },
};

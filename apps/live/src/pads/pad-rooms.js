import { randomBytes as cryptoRandomBytes } from 'node:crypto';
import { makeCode } from '../parties/codes.js';

export const MAX_PHONES = 4;

// A room lives as long as the game that opened it: phones join it by its code and leave on their
// own, and the room closes with the game's socket.
export function createPadRooms({ randomBytes = cryptoRandomBytes } = {}) {
  const rooms = new Map();

  function open({ game, host }) {
    const code = makeCode(randomBytes, (taken) => rooms.has(taken));
    const room = { code, game, host, phones: new Map() };
    rooms.set(code, room);

    return room;
  }

  function join({ game, code, phone }) {
    const room = rooms.get(code);
    if (!room || room.game !== game) {
      return { reason: 'no-room' };
    }

    const slot = freeSlot(room);
    if (!slot) {
      return { reason: 'full' };
    }

    room.phones.set(slot, phone);

    return { room, slot };
  }

  function leave(room, slot) {
    room.phones.delete(slot);
  }

  function close(room) {
    rooms.delete(room.code);
  }

  return { open, join, leave, close, size: () => rooms.size };
}

function freeSlot(room) {
  for (let slot = 1; slot <= MAX_PHONES; slot++) {
    if (!room.phones.has(slot)) {
      return slot;
    }
  }

  return 0;
}

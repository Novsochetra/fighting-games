import { randomBytes as cryptoRandomBytes } from 'node:crypto';
import { makeCode } from '../parties/codes.js';
import { freeSeatId, MAX_PILOTS, syncSeats } from './arena-seats.js';

export const MAX_ROOMS = 200;
// three is the number of worlds of the arena's one game; a public room has no maker to `set` it
const DEFAULT_SETTINGS = { map: 0, maps: 3, bots: 3, level: 1, seconds: 300, goal: 10 };

function newRoom({ code, game, open }) {
  return {
    code,
    game,
    open,
    phase: 'lobby',
    makerId: 0,
    settings: { ...DEFAULT_SETTINGS },
    startsAt: null,
    endsAt: null,
    nextAt: null,
    heardAt: 0,
    seats: new Map(),
    tally: {},
    states: new Map(),
    lastDown: new Map(),
  };
}

// a Map keeps the order people sat down in, so its first is the longest seated
function sit(room, pilot, now) {
  const seat = { ...pilot, id: freeSeatId(room), ready: false };
  room.seats.set(seat.id, seat);
  room.makerId ||= seat.id;
  room.heardAt = now;
  syncSeats(room);

  return seat;
}

function countOf(rooms) {
  const pilots = rooms.reduce((sum, room) => sum + room.seats.size, 0);

  return { pilots, rooms: rooms.length };
}

export function createArenaRooms({ randomBytes = cryptoRandomBytes } = {}) {
  const rooms = new Map();
  const roomsOf = (game) => [...rooms.values()].filter((room) => room.game === game);
  const close = (room) => rooms.delete(room.code);

  function open({ game, open: isPublic }) {
    if (rooms.size >= MAX_ROOMS) {
      return null;
    }

    const code = makeCode(randomBytes, (taken) => rooms.has(taken));
    const room = newRoom({ code, game, open: isPublic });
    rooms.set(code, room);

    return room;
  }

  function leave(room, seat) {
    room.seats.delete(seat.id);
    if (room.seats.size === 0) {
      close(room);
      return;
    }

    if (room.makerId === seat.id) {
      room.makerId = room.seats.keys().next().value;
    }

    syncSeats(room);
  }

  const find = (game, code) => roomsOf(game).find((room) => room.code === code) ?? null;
  const hasSeat = (room) => room.open && room.seats.size < MAX_PILOTS;
  const findPublic = (game) => roomsOf(game).find(hasSeat) ?? null;
  const all = () => [...rooms.values()];
  const countsOf = (game) => countOf(roomsOf(game));

  return { open, sit, leave, close, find, findPublic, all, countsOf, size: () => rooms.size };
}

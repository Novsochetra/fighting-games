import { checkName } from '../parties/checks.js';
import { normalizeCode } from '../parties/codes.js';
import { startMatch } from './arena-match.js';
import { MAX_PILOTS } from './arena-seats.js';

function orNull(read) {
  try {
    return read();
  } catch {
    return null;
  }
}

function joinRoom(rooms, { game, code }) {
  const typed = orNull(() => normalizeCode(code));
  const room = typed && rooms.find(game, typed);
  if (!room) {
    return { reason: 'no-room' };
  }

  return room.seats.size < MAX_PILOTS ? { room } : { reason: 'full' };
}

function findRoom(rooms, { role, game, code }) {
  if (role === 'join') {
    return joinRoom(rooms, { game, code });
  }

  const open = role === 'quick';
  const room = (open && rooms.findPublic(game)) || rooms.open({ game, open });

  return room ? { room } : { reason: 'busy' };
}

// The name is checked first: no room is opened for someone who is then turned away.
export function admit(rooms, { ask, socket, now }) {
  const name = orNull(() => checkName(ask.name));
  if (!name) {
    return { reason: 'bad-name' };
  }

  const { room, reason } = findRoom(rooms, ask);
  if (!room) {
    return { reason };
  }

  const seat = rooms.sit(room, { name, look: ask.look, socket }, now);
  // a public room never waits in a lobby
  if (room.open && room.phase === 'lobby') {
    startMatch(room, now);
  }

  return { room, seat };
}

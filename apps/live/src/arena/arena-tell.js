import { sendTo } from '../sockets/talk.js';
import { finishMatch, winnerOf } from './arena-match.js';
import { botIds, ownsPilot } from './arena-seats.js';

export function tell(room, message, except = null) {
  for (const seat of room.seats.values()) {
    if (seat !== except) {
      sendTo(seat.socket, message);
    }
  }
}

// A public room reports the bots it really has, so bot ids follow from `bots` in every room
export function roomView(room) {
  const { phase, open, makerId, startsAt, endsAt, nextAt, tally } = room;
  const settings = open ? { ...room.settings, bots: botIds(room).length } : room.settings;
  const pilots = [...room.seats.values()].map(({ id, name, look, ready }) => ({
    id,
    name,
    look,
    ready,
  }));

  return { phase, open, maker: makerId, settings, startsAt, endsAt, nextAt, pilots, tally };
}

export function tellRoom(room, now, except) {
  tell(room, { type: 'room', now, room: roomView(room) }, except);
}

export function endMatch(room, now) {
  finishMatch(room, now);
  tell(room, { type: 'over', winner: winnerOf(room.tally), tally: room.tally });
  tellRoom(room, now);
}

export function sendSkies(room, now) {
  if (room.states.size === 0) {
    return;
  }

  for (const seat of room.seats.values()) {
    const others = [...room.states].filter(([id]) => !ownsPilot(room, seat, id));
    if (others.length > 0) {
      sendTo(seat.socket, { type: 'skies', now, s: Object.fromEntries(others) });
    }
  }

  room.states.clear();
}

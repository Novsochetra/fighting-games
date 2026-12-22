export const MAX_PILOTS = 8;
const FIRST_BOT = 11;
// a public room fills up to this many with bots, so nobody waits alone
const PUBLIC_PILOTS = 4;

export function botIds(room) {
  const wanted = room.open ? PUBLIC_PILOTS - room.seats.size : room.settings.bots;
  const count = Math.max(0, Math.min(wanted, MAX_PILOTS - room.seats.size));

  return Array.from({ length: count }, (_, i) => FIRST_BOT + i);
}

export function freeSeatId(room) {
  for (let id = 1; id <= MAX_PILOTS; id++) {
    if (!room.seats.has(id)) {
      return id;
    }
  }

  return 0;
}

export function syncSeats(room) {
  const ids = [...room.seats.keys(), ...botIds(room)];
  room.tally = Object.fromEntries(ids.map((id) => [id, room.tally[id] ?? [0, 0]]));

  for (const kept of [room.states, room.lastDown]) {
    for (const id of [...kept.keys()].filter((key) => !ids.includes(key))) {
      kept.delete(id);
    }
  }
}

// The maker's browser flies the bots, so it speaks for them
export function ownerOf(room, id) {
  const bot = botIds(room).includes(id);

  return room.seats.get(bot ? room.makerId : id) ?? null;
}

export function ownsPilot(room, seat, id) {
  return ownerOf(room, id) === seat;
}

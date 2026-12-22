import { syncSeats } from './arena-seats.js';

const COUNTDOWN_MS = 4000;
const NEXT_MATCH_MS = 12_000;
// a jet blown apart may be reported by more than one hit of the same moment
const DOWN_GAP_MS = 1500;

export function startMatch(room, now) {
  room.phase = 'flying';
  room.startsAt = now + COUNTDOWN_MS;
  room.endsAt = room.startsAt + room.settings.seconds * 1000;
  room.nextAt = null;
  room.tally = {};
  room.states.clear();
  room.lastDown.clear();
  syncSeats(room);
}

export function finishMatch(room, now) {
  room.phase = 'over';
  room.nextAt = room.open ? now + NEXT_MATCH_MS : null;
  room.states.clear();
}

export function startNextMatch(room, now) {
  const { map, maps } = room.settings;
  room.settings.map = (map + 1) % maps;
  startMatch(room, now);
}

export function backToLobby(room) {
  room.phase = 'lobby';
  room.startsAt = null;
  room.endsAt = null;
  room.nextAt = null;

  for (const seat of room.seats.values()) {
    seat.ready = false;
  }
}

export function countDown(room, { id, by }, now) {
  if (now - (room.lastDown.get(id) ?? -Infinity) < DOWN_GAP_MS) {
    return null;
  }

  room.lastDown.set(id, now);

  const scorer = Object.hasOwn(room.tally, by) ? by : 0;
  room.tally[id][1] += 1;
  if (scorer && scorer !== id) {
    room.tally[scorer][0] += 1;
  }

  return { id, by: scorer };
}

export function goalReached(room) {
  return Object.values(room.tally).some(([points]) => points >= room.settings.goal);
}

export function winnerOf(tally) {
  const ranked = Object.entries(tally).sort(
    ([, one], [, other]) => other[0] - one[0] || one[1] - other[1],
  );
  const [first, second] = ranked;
  if (!first || first[1][0] === 0) {
    return 0;
  }

  const level = second && second[1][0] === first[1][0] && second[1][1] === first[1][1];

  return level ? 0 : Number(first[0]);
}

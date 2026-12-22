import { packJet } from './packed-jet.js';

const TELL_SECONDS = 0.05;

const round = (value) => Math.round(value * 10) / 10;

export const createLink = (room) => ({
  down: (id, by) => room.say({ type: 'down', id, by }),

  dodge: ({ id }) => room.say({ type: 'event', id: room.you, kind: 'dodge', n: [id] }),

  gunHit: (to, { by, damage }) =>
    room.say({ type: 'event', id: by, kind: 'hit', n: [to, damage], to }),

  launch: ({ id, from, target, mark, rail }) => {
    const numbers = [id, rail, target ?? 0, ...(mark ?? [0, 0, 0]).map(round)];
    room.say({ type: 'event', id: from, kind: 'launch', n: numbers });
  },
});

export function createTeller(room) {
  let untold = 0;

  return (match, seconds) => {
    untold += seconds;
    if (untold < TELL_SECONDS) {
      return;
    }

    untold = 0;
    for (const seat of match.seats.filter(({ control }) => control !== 'far')) {
      room.say({ type: 'state', id: seat.id, s: packJet(seat) });
    }
  };
}

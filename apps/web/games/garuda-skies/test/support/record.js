import { botMatch, flyFor } from './bot-match.js';
import { hillLand } from './land.js';
import { withPortableMath } from '../../../../packages/recording/src/portable-math.js';

// Rounds come several a second, so they are only counted; the rest are written out one a line.
const COUNTED = new Set(['round', 'hurt']);

const whole = (value) => Math.round(value);

const written = (step, { type, seat, by, weapon, inAir, prey, winner, missile }) => ({
  step,
  type,
  seat: seat?.id,
  by: by ?? missile?.from,
  weapon,
  inAir,
  prey: prey?.id,
  winner,
});

function endOf({ seats, phase, winner, left }) {
  return {
    phase,
    winner,
    left: whole(left),
    seats: seats.map(({ id, points, downs, hull, alive, jet }) => ({
      id,
      points,
      downs,
      hull: whole(hull),
      alive,
      place: [jet.x, jet.y, jet.z].map(whole),
    })),
  };
}

export function recordRun({ seconds, ...setup }) {
  return withPortableMath(() => {
    const match = botMatch({ terrain: hillLand(600), ...setup });
    const events = [];
    const counted = {};
    flyFor(match, seconds, (drained, step) => {
      for (const event of drained) {
        if (COUNTED.has(event.type)) {
          const key = `${event.type} ${event.weapon ?? 'fired'}`;
          counted[key] = (counted[key] ?? 0) + 1;
        } else {
          events.push(written(step, event));
        }
      }
    });

    return { end: endOf(match), counted, events };
  });
}

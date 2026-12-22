import { AIRCRAFT } from '../../src/data/aircraft.js';
import { seededRandom } from '../../src/lib/random.js';
import { createMatch } from '../../src/sim/match.js';
import { startPlaces } from '../../src/sim/places.js';
import { createSeat } from '../../src/sim/seat.js';
import { STEP } from './pilots.js';

const FIRST_BOT = 11;

const idOf = (i) => (i ? FIRST_BOT + i - 1 : 1);

export function botMatch({ world, count, level, terrain, rules, seed = 7 }) {
  const places = startPlaces({ world, count, terrain });
  const seats = places.map((start, i) =>
    createSeat({ id: idOf(i), name: `Bot ${i}`, look: i % AIRCRAFT.length, control: 'bot', start }),
  );

  return createMatch({ terrain, seats, rules: { level, ...rules }, random: seededRandom(seed) });
}

export function flyFor(match, seconds, watch = () => {}) {
  const steps = Math.round(seconds / STEP);
  for (let step = 0; step < steps && match.phase !== 'over'; step++) {
    match.step(STEP);
    watch(match.drain(), step);
  }
}

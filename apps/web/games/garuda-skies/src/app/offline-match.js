import { AIRCRAFT } from '../data/aircraft.js';
import { BOT_NAMES, DOGFIGHT } from '../data/rules.js';
import { createMatch } from '../sim/match.js';
import { startPlaces } from '../sim/places.js';
import { createSeat } from '../sim/seat.js';
import { Flight } from './flight.js';

const FIRST_BOT = 11;
const COUNTDOWN = 3.4;

const RULES = {
  dogfight: { ...DOGFIGHT, countdown: COUNTDOWN },
  free: { endless: true },
};

function seatsFor({ settings }, places) {
  return places.map((start, i) =>
    createSeat({
      id: i ? FIRST_BOT + i - 1 : 1,
      name: i ? BOT_NAMES[i - 1] : settings.name,
      look: (settings.look + i) % AIRCRAFT.length,
      control: i ? 'bot' : 'you',
      start,
    }),
  );
}

export function startOffline(app) {
  const { world, terrain } = app.worlds.current;
  const { settings } = app;
  const { mode } = app.choices;
  const count = mode === 'free' ? 1 : settings.bots + 1;
  const seats = seatsFor(app, startPlaces({ world: world.id, count, terrain }));
  const rules = { ...RULES[mode], level: settings.level };
  const match = createMatch({ terrain, seats, rules });

  return new Flight({ app, world, terrain, match, you: seats[0] });
}

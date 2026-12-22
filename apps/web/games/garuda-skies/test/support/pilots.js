import { AIRCRAFT } from '../../src/data/aircraft.js';
import { createMatch } from '../../src/sim/match.js';
import { createSeat } from '../../src/sim/seat.js';
import { flatLand } from './land.js';

export const STEP = 1 / 30;

const START = { x: 1000, y: 400, z: 1000, heading: 0 };

export function seatAt(id, { look = 0, control = 'you', ...start } = {}) {
  return createSeat({
    id,
    name: `Pilot ${id}`,
    look: look % AIRCRAFT.length,
    control,
    start: { ...START, ...start },
  });
}

export function openSkies(seats, { rules = {}, terrain = flatLand(), random = () => 0.5 } = {}) {
  seats.forEach((seat) => {
    seat.shield = 0;
  });

  return createMatch({ terrain, seats, random, rules: { seconds: 300, goal: 10, ...rules } });
}

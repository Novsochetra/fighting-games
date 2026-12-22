import { AIRCRAFT } from '../data/aircraft.js';
import { RAIL_COUNT, SHIELD_SECONDS } from '../data/rules.js';
import { createJet } from './jet.js';

// A seat is one pilot in the match. `control` says who flies it: `you`, a `bot` this page runs, or
// `far`, somebody else's page.
export function createSeat({ id, name, look, control, start }) {
  const aircraft = AIRCRAFT[look] ?? AIRCRAFT[0];

  return {
    id,
    name,
    look,
    control,
    aircraft,
    jet: createJet(start, aircraft.flight),
    points: 0,
    downs: 0,
    ...freshBody(aircraft),
  };
}

function freshBody(aircraft) {
  return {
    alive: true,
    away: 0,
    hull: aircraft.fight.hull,
    shield: SHIELD_SECONDS,
    unhurt: 0,
    boost: 1,
    boostSpent: false,
    rails: Array(RAIL_COUNT).fill(0),
    lock: { target: null, held: 0 },
    gun: { wait: 0, firing: false, target: null },
    lastHitBy: 0,
  };
}

export const refresh = (seat, start) =>
  Object.assign(seat, freshBody(seat.aircraft), { jet: createJet(start, seat.aircraft.flight) });

export const isLocked = ({ lock }) => lock.target !== null && lock.held >= 1;

export const isOwned = ({ control }) => control !== 'far';

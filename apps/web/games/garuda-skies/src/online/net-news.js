import { directionTo } from '../lib/axes.js';
import { GUN } from '../data/rules.js';
import { fall, hurt, seatOf } from '../sim/combat.js';
import { createMissile, loseTarget } from '../sim/missiles.js';
import { isOwned } from '../sim/seat.js';
import { createTracer } from '../sim/tracers.js';

const FAR_REACH = 800;
const RAILS_MASK = 3;

const EVENTS = {
  launch: (match, seat, [id, rail, target, ...mark]) => {
    const goal = target ? { target, mark: null } : { target: null, mark };
    const missile = createMissile(seat, { id, rail: rail & RAILS_MASK, ...goal });
    match.missiles.push(missile);
    match.emit('launch', { seat, missile });
  },

  dodge: (match, _seat, [id]) => {
    match.missiles.filter((missile) => missile.id === id).forEach(loseTarget);
  },

  hit: (match, seat, [id]) => {
    const target = seatOf(match, id);
    if (target && isOwned(target)) {
      hurt(match, target, { by: seat.id, damage: GUN.damage, weapon: 'gun' });
    }
  },
};

export function hearEvent(match, { id, kind, n: numbers }) {
  const seat = seatOf(match, id);
  if (seat && Object.keys(EVENTS).includes(kind)) {
    EVENTS[kind](match, seat, numbers);
  }
}

export function hearSkies(match, { now, s: states }) {
  for (const [id, numbers] of Object.entries(states)) {
    seatOf(match, Number(id))?.track?.hear(numbers, now);
  }
}

export function hearDown(match, { id, by }) {
  const seat = seatOf(match, id);
  if (seat?.track && seat.alive) {
    seat.track.fell();
    fall(match, seat, by);
  }
}

// Rounds are not sent one by one: a far jet only says that it fires, and its tracers are made here.
export function drawFarRounds(match, seconds) {
  for (const seat of match.seats.filter(({ control }) => control === 'far')) {
    seat.gun.wait -= seconds;
    if (seat.gun.firing && seat.gun.wait <= 0) {
      seat.gun.wait = GUN.gap;
      const dir = directionTo(seat.jet.heading, seat.jet.pitch);
      match.tracers.push(createTracer(seat, { dir, reach: FAR_REACH }));
      match.emit('farRound', { seat });
    }
  }
}

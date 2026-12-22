import { MEND_AFTER, MEND_RATE, RETURN_SECONDS, SHIELD_SECONDS } from '../data/rules.js';
import { spotOf } from './jet.js';
import { returnPlace } from './places.js';
import { breakLock } from './lock.js';
import { refresh } from './seat.js';

export const seatOf = (match, id) => match.seats.find((seat) => seat.id === id) ?? null;

// Only the page that flies a jet may hurt it or say it went down; the others are told.
export function hurt(match, seat, { by, damage, weapon }) {
  if (!seat.alive || seat.shield > 0 || match.phase !== 'flying') {
    return;
  }

  seat.hull -= damage;
  seat.unhurt = 0;
  seat.lastHitBy = by;
  match.emit('hurt', { seat, by, damage, weapon });

  if (seat.hull <= 0) {
    fall(match, seat, by);
    match.link?.down(seat.id, by);
  }
}

export function fall(match, seat, by) {
  seat.alive = false;
  seat.hull = 0;
  seat.away = RETURN_SECONDS;
  seat.gun.firing = false;
  breakLock(seat);
  match.emit('down', { seat, by, spot: spotOf(seat.jet) });

  if (!match.link) {
    countDown(match, seat, by);
  }
}

function countDown(match, seat, by) {
  const winner = seatOf(match, by);
  seat.downs += 1;

  if (winner && winner !== seat) {
    winner.points += 1;
  }
}

export function comeBack(match, seat, start) {
  refresh(seat, start);
  match.emit('back', { seat });
}

export function waitToReturn(match, seat, seconds) {
  seat.away -= seconds;

  if (seat.away <= 0) {
    const { seats, terrain, random } = match;
    comeBack(match, seat, returnPlace({ seats, away: seat, terrain, random }));
  }
}

export function mend(seat, seconds) {
  const { hull } = seat.aircraft.fight;
  seat.shield = Math.max(0, seat.shield - seconds);
  seat.unhurt += seconds;
  seat.rails = seat.rails.map((wait) => Math.max(0, wait - seconds));

  if (seat.unhurt > MEND_AFTER) {
    seat.hull = Math.min(hull, seat.hull + MEND_RATE * seconds);
  }
}

export const dropShield = (seat) => {
  seat.shield = Math.min(seat.shield, SHIELD_SECONDS * 0.1);
};

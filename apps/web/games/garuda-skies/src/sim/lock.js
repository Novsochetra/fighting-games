import { LOCK } from '../data/rules.js';
import { nearestToNose } from './aim.js';

const isInSight = (seat, target) =>
  nearestToNose(seat, [target], { ...LOCK, cone: LOCK.cone * 1.2 }) !== null;

// Holds on to its target while it stays in sight, so the brackets never flicker between two jets.
export function keepLock(seat, seats, seconds) {
  const { lock } = seat;
  const held = lock.target !== null && seats.find(({ id }) => id === lock.target);

  if (!held || !held.alive || held.shield > 0 || !isInSight(seat, held)) {
    const next = nearestToNose(
      seat,
      seats.filter(({ shield }) => shield <= 0),
      LOCK,
    );
    lock.target = next ? next.id : null;
    lock.held = 0;
    return false;
  }

  const before = lock.held;
  lock.held = Math.min(1, before + seconds / (LOCK.seconds * held.aircraft.fight.unseen));

  return before < 1 && lock.held === 1;
}

export function breakLock(seat) {
  seat.lock.held = 0;
}

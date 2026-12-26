import { BREATH } from '../../data/gallop-balaha.js';
import { BALAHA } from '../../data/gallop-run.js';

export function stepAt(steps, clock) {
  let start = 0;
  for (const step of steps) {
    if (clock < start + step.ticks) {
      return { step, at: clock - start };
    }

    start += step.ticks;
  }

  return null;
}

export function perform(horse, steps) {
  const now = stepAt(steps, horse.clock - 1);
  if (!now) {
    return null;
  }

  const { step, at } = now;
  const out = step.breathes && Math.floor(at / BREATH) % 2 === 1;
  horse.pose = out ? step.breathes : step.pose;
  horse.facing = step.facing;
  horse.hop = 0;

  return now;
}

export function idle({ clock }) {
  const { paws, stroke, every } = BALAHA.waits;
  const pawing = (clock % every) - (every - paws);
  if (pawing >= 0) {
    return Math.floor(pawing / stroke) % 2 ? 'stand' : 'lower';
  }

  return Math.floor(clock / BALAHA.waits.breath) % 2 ? 'breathe' : 'stand';
}

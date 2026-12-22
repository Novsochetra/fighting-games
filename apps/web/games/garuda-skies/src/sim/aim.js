import { clamp } from '../lib/scalar.js';
import { add, dot, lengthOf, normalize, scale, subtract } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { pathOf, spotOf, velocityOf } from './jet.js';

export function angleTo(jet, offset) {
  return Math.acos(clamp(dot(pathOf(jet), normalize(offset)), -1, 1));
}

export function leadOffset(shooter, target, roundSpeed) {
  const offset = offsetBetween(spotOf(shooter), spotOf(target));
  const drift = subtract(velocityOf(target), velocityOf(shooter));
  const seconds = lengthOf(offset) / roundSpeed;

  return add(offset, scale(drift, seconds));
}

export function nearestToNose(seat, others, { reach, cone }) {
  let best = null;
  let bestScore = Infinity;

  for (const other of others) {
    if (other === seat || !other.alive) {
      continue;
    }

    const offset = offsetBetween(spotOf(seat.jet), spotOf(other.jet));
    const distance = lengthOf(offset);
    const angle = angleTo(seat.jet, offset);
    const score = angle + (distance / reach) * 0.22;
    if (distance < reach && angle < cone && score < bestScore) {
      best = other;
      bestScore = score;
    }
  }

  return best;
}

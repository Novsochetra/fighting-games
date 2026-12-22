import { GUN } from '../data/rules.js';
import { randomOffset } from '../lib/random.js';
import { add, lengthOf, normalize } from '../lib/vectors.js';
import { angleTo, leadOffset, nearestToNose } from './aim.js';

const ROLLING_LUCK = 0.12;

function hitChance(target, angle, distance, skill) {
  const straight = 1 - (angle / GUN.cone) ** 2 * 0.6;
  const near = 1 - (distance / GUN.reach) * 0.45;
  const steady = target.jet.rollLeft > 0 ? ROLLING_LUCK : 1;

  return straight * near * steady * skill;
}

export function runGun(seat, seats, { seconds, skill = 0.85, random }) {
  const { gun } = seat;
  gun.wait -= seconds;

  const target = nearestToNose(seat, seats, GUN);
  gun.target = target ? target.id : null;
  gun.firing = false;
  if (!target || target.shield > 0) {
    return null;
  }

  const lead = leadOffset(seat.jet, target.jet, GUN.speed);
  const angle = angleTo(seat.jet, lead);
  if (angle > GUN.cone) {
    return null;
  }

  gun.firing = true;
  if (gun.wait > 0) {
    return null;
  }

  gun.wait = GUN.gap;
  const distance = lengthOf(lead);
  const isHit = random() < hitChance(target, angle, distance, skill);
  const miss = isHit ? 0.6 : 11;
  const spread = [0, 0, 0].map(() => randomOffset(miss, random));

  return { target, isHit, dir: normalize(add(lead, spread)), distance };
}

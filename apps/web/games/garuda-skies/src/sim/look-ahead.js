import { clamp } from '../lib/scalar.js';

const CEILING = 2300;

export const roomOver = (height) => (height > 1 ? 24 : 8);

const heightAhead = (jet, terrain, distance) => {
  const reach = distance * Math.cos(jet.pitch);

  return terrain.height(
    jet.x + Math.sin(jet.heading) * reach,
    jet.z + Math.cos(jet.heading) * reach,
  );
};

// How steep a dive may be and still flare out: a pull-up is an arc, and this is where it bottoms.
export function steepestDive(jet, terrain) {
  let floor = 0;
  for (let distance = 0; distance <= 480; distance += 60) {
    const height = heightAhead(jet, terrain, distance);
    floor = Math.max(floor, height + roomOver(height));
  }

  const room = Math.max(0, jet.y - floor);
  const arc = jet.speed / jet.flight.climb;

  return -Math.acos(clamp(1 - room / arc, 0.2, 1)) * 0.92;
}

export function neededClimb(jet, terrain) {
  let steepest = -2;
  for (let distance = 40; distance <= 1700; distance *= 1.32) {
    const height = heightAhead(jet, terrain, distance);
    const rise = height + roomOver(height) + distance * 0.02 - jet.y;
    steepest = height <= 1 ? steepest : Math.max(steepest, Math.atan2(rise, distance));
  }

  return steepest > 0 ? steepest + 0.1 : steepest;
}

export const highestPitch = (jet) => clamp((CEILING - jet.y) / 400, -0.4, 1.15);

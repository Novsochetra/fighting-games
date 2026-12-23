import { clamp } from '../../lib/math.js';
import { riderFloor } from '../../sim/stage/ride-motion.js';

// how much of their ground shadow the heroes throw on a ride: all of it, but on one that lets them drop
// through open air (`shadeFrom`: how many rows over the floor ahead it comes in from) none on the way
export function shadeOfRiders(ride, art, { scroll, travel }) {
  if (!art?.shadeFrom || scroll <= 0) {
    return 1;
  }

  const over = travel - scroll + ride.to.floor - riderFloor(ride);

  return clamp(1 - over / art.shadeFrom, 0, 1);
}

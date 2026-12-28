import { VIEW_HEIGHT } from '../../../../src/config.js';
import { rideLayout } from '../../../../src/render/ride/ride-layout.js';

// a ride is a tall picture of its own, from the top of the higher zone to the foot of the lower one,
// and the screen goes over it from one end to the other
export const rideArt = (backdrop, ride) => backdrop?.rides?.[ride.art] ?? null;

export const rideHeight = (ride, art) => rideLayout(ride, art).travel + VIEW_HEIGHT;

export function rideTop(ride, art) {
  const { scroll, travel, direction } = rideLayout(ride, art);

  return direction > 0 ? travel - scroll : scroll;
}

export function shareAt(ride, art, top) {
  const away = (time) => Math.abs(rideTop({ ...ride, time }, art) - top);
  let best = 0;
  for (let time = 1; time <= ride.length; time++) {
    best = away(time) < away(best) ? time : best;
  }

  return best / ride.length;
}

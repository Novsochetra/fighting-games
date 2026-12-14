import { VIEW_HEIGHT } from '../../config.js';
import { rideDirection, rideProgress } from '../../sim/stage/ride-motion.js';

// how far the picture has scrolled: a screen and the shaft between the two zones, all told
export function rideLayout(ride, art) {
  const shaftHeight = art?.shaft.height ?? 0;
  const progress = rideProgress(ride);
  const travel = VIEW_HEIGHT + shaftHeight;

  return {
    progress,
    travel,
    shaftHeight,
    scroll: Math.round(progress * travel),
    direction: rideDirection(ride),
  };
}

// a shaft that ends at the zone ahead (`endsAtArrival`) stands no higher than that zone's walk line
export function arrivalRow(ride, art, { scroll, travel, direction }) {
  if (!art?.shaft.endsAtArrival || direction < 0) {
    return null;
  }

  return scroll - travel + ride.to.floor;
}

export function ropeSkyRow(carrier, { layout, offsetY }) {
  const sky = -offsetY - 8;
  if (!Number.isFinite(carrier?.ropeTop)) {
    return sky;
  }

  const ahead = layout.direction * (layout.scroll - layout.travel);

  return Math.max(sky, ahead + carrier.ropeTop - offsetY);
}

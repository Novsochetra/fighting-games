import { rideZoneId, zoneIdAt } from './mark-places.js';

export function circleOfNote({ area, cameraX, mission, ride }, top) {
  const { left, width, height } = area;
  if (ride) {
    return { zone: rideZoneId(ride.zone), box: [left, Math.round(top) + area.top, width, height] };
  }

  const x = Math.round(cameraX) + left;

  return { zone: zoneIdAt(mission, x + width / 2), box: [x, area.top, width, height] };
}

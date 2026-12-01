import { GROUND_Y } from '../../config.js';

function zoneLandings(spec, zone) {
  const landings = [];
  if (spec.lake && spec.piers) {
    const [near, far] = spec.piers;
    landings.push({ kind: near, x: zone.left + spec.lake[0], y: GROUND_Y });
    landings.push({ kind: far, x: zone.left + spec.lake[1], y: GROUND_Y });
  }

  if (spec.raft) {
    landings.push({ kind: spec.raft, x: (zone.left + zone.right) / 2, y: GROUND_Y });
  }

  return landings;
}

export function layoutLandings(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, index) => zoneLandings(spec, zones[index]));
}

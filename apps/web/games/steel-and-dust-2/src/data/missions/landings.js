import { GROUND_Y } from '../../config.js';

// a pier stands on the road's line, or on a step above or below it: [kind, rise]
function zoneLandings(spec, zone) {
  const landings = [];
  if (spec.lake && spec.piers) {
    spec.piers.forEach((pier, end) => {
      const [kind, rise = 0] = [pier].flat();
      landings.push({ kind, x: zone.left + spec.lake[end], y: GROUND_Y - rise });
    });
  }

  if (spec.raft) {
    landings.push({ kind: spec.raft, x: (zone.left + zone.right) / 2, y: GROUND_Y });
  }

  return landings;
}

export function layoutLandings(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, index) => zoneLandings(spec, zones[index]));
}

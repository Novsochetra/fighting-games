// the road as the timeline lays it out: a ride carries the heroes over a stretch of it, which
// nobody walks, so a seek there lands where the ride sets them down
const STEP_IN = 40;

export function rideStretches(mission) {
  return mission.zones.flatMap((zone, i) => {
    const next = mission.zones[i + 1];

    return zone.exit && next ? [{ from: zone.right, to: next.left, zone: i }] : [];
  });
}

export function reachableX(mission, x) {
  const onRoad = Math.min(Math.max(x, STEP_IN), mission.length - STEP_IN);
  const stretch = rideStretches(mission).find(({ from, to }) => onRoad > from && onRoad < to);

  return stretch ? stretch.to + STEP_IN : onRoad;
}

export function zoneIndexAt(mission, x) {
  const ahead = mission.zones.findIndex((zone) => x < zone.right);

  return ahead < 0 ? mission.zones.length - 1 : ahead;
}

// past a ride the camera never looks back down the road the ride carried the heroes over
export function roadStartAt(mission, x) {
  const landed = rideStretches(mission).filter(({ to }) => to <= x);

  return landed.length ? landed[landed.length - 1].to : 0;
}

export function zoneStartX(mission, zoneIndex) {
  return zoneIndex === 0 ? STEP_IN : mission.zones[zoneIndex].left + STEP_IN;
}

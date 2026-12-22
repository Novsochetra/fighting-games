// the road as the timeline lays it out: a ride carries the heroes over a stretch of it, which
// nobody walks, so the timeline plays the ride's time over it
const STEP_IN = 40;

export function rideStretches(mission) {
  return mission.zones.flatMap((zone, i) => {
    const next = mission.zones[i + 1];

    return zone.exit && next ? [{ from: zone.right, to: next.left, zone: i }] : [];
  });
}

// a zone a ride reaches starts on the spot the ride sets the heroes down at, as the game does
function landingX({ x, width, shift }) {
  return Math.round(x + width / 2 + shift);
}

const stretchAt = (mission, x) =>
  rideStretches(mission).find(({ from, to }) => x > from && x < to) ?? null;

export function rideSpotAt(mission, x) {
  const stretch = stretchAt(mission, x);

  return stretch && { zone: stretch.zone, share: (x - stretch.from) / (stretch.to - stretch.from) };
}

export function rideName({ kind, down }) {
  if (kind === 'fall') {
    return 'Fall';
  }

  return down ? 'Lift down' : 'Lift up';
}

export function rideLabel(mission, { zone, share }) {
  const [left, ahead] = mission.zones.slice(zone, zone + 2);

  return `${rideName(left.exit)} to ${ahead.label} · ${Math.round(share * 100)}%`;
}

// where the hero can stand: a spot on a ride's stretch is the one the ride sets the hero down at
export function reachableX(mission, x) {
  const onRoad = Math.min(Math.max(x, STEP_IN), mission.length - STEP_IN);
  const stretch = stretchAt(mission, onRoad);

  return stretch ? landingX(mission.zones[stretch.zone].exit) : onRoad;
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
  if (zoneIndex === 0) {
    return STEP_IN;
  }

  const { exit } = mission.zones[zoneIndex - 1];

  return exit ? landingX(exit) : mission.zones[zoneIndex].left + STEP_IN;
}

export function nameAt(mission, x) {
  const ride = rideSpotAt(mission, x);

  return ride
    ? rideLabel(mission, ride)
    : `${mission.zones[zoneIndexAt(mission, x)].label} · x ${x}`;
}

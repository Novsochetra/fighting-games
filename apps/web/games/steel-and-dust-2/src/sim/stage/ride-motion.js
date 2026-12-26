// a lift eases off and eases to a stop; a fall drops away fast and slows only as the floor comes
// up: [ticks gathering speed, ticks slowing], unless the zone's `exit` gives its own `ease`
const EASE = { lift: [40, 40], fall: [12, 20] };

// a ride may lie still at its end for its last ticks (`rests`), its heroes still aboard
function phaseOf(ride) {
  const total = Math.max(1, ride.length - ride.brace - (ride.rests ?? 0));
  const [easeIn, easeOut] = ride.ease ?? EASE[ride.kind];
  const time = Math.min(total, Math.max(0, ride.time - ride.brace));

  return {
    time,
    total,
    easeIn: Math.min(easeIn, total / 2),
    easeOut: Math.min(easeOut, total / 2),
  };
}

// how far along its way a ride is, 0 to 1, at a speed that climbs, holds and falls away again;
// nothing moves while it braces
export function rideProgress(ride) {
  const { time, total, easeIn, easeOut } = phaseOf(ride);
  const speed = 1 / (total - (easeIn + easeOut) / 2);
  if (time < easeIn) {
    return (speed * time * time) / (2 * easeIn);
  }

  if (time <= total - easeOut) {
    return speed * (easeIn / 2 + time - easeIn);
  }

  const left = total - time;

  return 1 - (speed * left * left) / (2 * Math.max(1, easeOut));
}

// a lift climbs, so the picture scrolls down past the heroes; a fall, or a lift going `down`,
// scrolls it up
export const rideDirection = (ride) => (ride.kind === 'fall' || ride.down ? -1 : 1);

const lerp = (from, to, share) => from + (to - from) * Math.min(1, Math.max(0, share));

// the heroes' feet on the screen: from the floor they left to the one they reach, by way of the
// height they ride at (`midFloor`) if the exit gives one
export function riderFloor(ride) {
  const { from, to, midFloor } = ride;
  if (midFloor === undefined || midFloor === null) {
    return Math.round(lerp(from.floor, to.floor, rideProgress(ride)));
  }

  const { time, total, easeIn, easeOut } = phaseOf(ride);
  if (time < total - easeOut) {
    return Math.round(lerp(from.floor, midFloor, time / Math.max(1, easeIn)));
  }

  return Math.round(lerp(midFloor, to.floor, (time - (total - easeOut)) / Math.max(1, easeOut)));
}

// the share of their way across the screen the heroes have gone: all along the ride, or, for one that
// asks (`driftOver`, [from, to], shares of the ride), eased between the two, so they go straight up
// out of the zone left and straight up into the zone ahead
function shareAcross(ride) {
  const progress = rideProgress(ride);
  if (!ride.driftOver) {
    return progress;
  }

  const [from, to] = ride.driftOver;
  const share = Math.min(1, Math.max(0, (progress - from) / (to - from)));

  return share * share * (3 - 2 * share);
}

// how far the heroes stand from where they will land, across the screen: a ride that lands them
// elsewhere on the screen than they left carries them over on the way
export function riderDrift(ride) {
  const { from, to } = ride;

  return Math.round((from.screenX - to.screenX) * (1 - shareAcross(ride)));
}

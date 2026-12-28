import { VIEW_WIDTH } from '../../../config.js';
import { clamp, lerp, shareOver } from '../../../lib/math.js';
import { rideProgress } from '../../../sim/stage/ride-motion.js';
import { sunMoved } from '../../../sim/stage/sun.js';
import { daybreakAge } from '../daybreak.js';

// how far the camera has crossed a zone, 0 to 1; a zone one screen wide is crossed as it is reached
function shareAcross(zone, cameraX) {
  const travel = zone.right - VIEW_WIDTH - zone.left;

  return travel > 0 ? clamp((cameraX - zone.left) / travel, 0, 1) : 0;
}

// how much of the sun is gone in a zone (`bite`, from its start to its end); it may stay as it was for
// the first part of the zone (`after`, a share of the way)
export function biteAcross({ bite, after = 0 }, share) {
  const [from, to] = bite;

  return lerp(from, to, shareOver([after, 1], share));
}

const lastReached = (zones, cameraX) =>
  Math.max(0, zones.filter((zone) => cameraX >= zone.left).length - 1);

// the phase of the sun as the road has it. Between two zones, on foot or on a ride, it goes from the
// end of the one left to the start of the one ahead, so it never jumps, whatever their numbers are
export function roadPhase(zones, looks, { cameraX, ride = null, zoneIndex = 0 }) {
  const lookOf = (index) => looks[zones[index]?.scene];
  if (ride) {
    const [left, ahead] = [lookOf(zoneIndex), lookOf(zoneIndex + 1)];

    return lerp(left.bite[1], (ahead ?? left).bite[ahead ? 0 : 1], rideProgress(ride));
  }

  const index = lastReached(zones, cameraX);
  const [zone, next] = [zones[index], zones[index + 1]];
  const leaves = zone.right - VIEW_WIDTH;
  if (!next || cameraX <= leaves) {
    return biteAcross(lookOf(index), shareAcross(zone, cameraX));
  }

  const between = shareOver([leaves, next.left], cameraX);

  return lerp(lookOf(index).bite[1], lookOf(index + 1).bite[0], between);
}

// how the sun comes back: [ticks since it began, phase]. It stays black a moment, one bead breaks out
// of its edge and stands there as the stone of a ring, then the light grows in steady steps
const RETURN = [
  [0, 1],
  [36, 1],
  [48, 1.03],
  [130, 1.035],
  [190, 1.12],
  [420, 1.7],
  [600, 2],
];

export function returnPhase(age) {
  const next = RETURN.findIndex(([tick]) => tick > age);
  if (next < 1) {
    return next === 0 ? 1 : 2;
  }

  const [[from, low], [to, high]] = [RETURN[next - 1], RETURN[next]];

  return lerp(low, high, shareOver([from, to], age));
}

// a boss that is only beaten, with nobody to call the sun back, gives it back as he falls
function sinceReturn(game) {
  const { sunBackAt } = game.stage ?? {};

  return sunBackAt === undefined ? daybreakAge(game) : game.tickCount - sunBackAt;
}

export function sunPhase({ game, mission, backdrop, cameraX }) {
  const age = sinceReturn(game);
  if (age >= 0) {
    return returnPhase(age);
  }

  const { exit, zoneIndex } = game.stage ?? {};
  const ride = exit?.phase === 'ride' ? exit : null;

  return (
    sunMoved(game) ?? roadPhase(mission.zones, backdrop.eclipse.zones, { cameraX, ride, zoneIndex })
  );
}

export const biteOf = (phase) => 1 - Math.abs(1 - phase);

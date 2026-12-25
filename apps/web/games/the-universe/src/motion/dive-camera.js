import { clamp, lerp, smooth } from '../sim/core.js';

const CLOSE = 6.5;
const FAR_LOOK = 60;
const SURFACE_GAP = 0.5;

// someone who looks at the whole coast from far away wants to stay there, not to be pulled under
export const wantsUnderView = (isUnder, distance) => isUnder && distance < FAR_LOOK;

export const easeDip = (dip, isUnder, dt) => lerp(dip, isUnder ? 1 : 0, clamp(dt * 6));

export const dipDistance = (distance, dip) => lerp(distance, Math.min(distance, CLOSE), dip);

// the sea hides a diver from a camera above it and a floater from one below, so both go together
export function dipHeight(height, { sea, floor, dip }) {
  const above = Math.max(height, sea + SURFACE_GAP);
  const below = Math.min(height, sea - SURFACE_GAP);

  return Math.max(floor, lerp(above, below, smooth(0.3, 0.7, dip)));
}

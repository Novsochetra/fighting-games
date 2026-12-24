import { clamp } from '../sim/core.js';
import { easeDip, wantsUnderView } from './dive-camera.js';
import { isUnderWater } from './swim.js';

export function waterState(before, { isSwimming, radius, sea, distance, dt }) {
  const under = isSwimming && isUnderWater(radius, sea);

  return {
    swim: isSwimming,
    under,
    dip: easeDip(before.dip ?? 0, wantsUnderView(under, distance), dt),
  };
}

export function splashStrength(before, after, rise) {
  const isGoingIn = after.swim && !before.swim;
  const isComingUp = before.under && !after.under;

  return isGoingIn || isComingUp ? clamp(Math.abs(rise) * 0.6, 1.5, 6) : 0;
}

export const breathEffort = (speed) => 0.35 + clamp(speed / 8);

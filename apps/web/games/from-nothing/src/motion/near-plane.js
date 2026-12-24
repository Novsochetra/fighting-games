import { clamp } from '../sim/core.js';

const HEIGHT_SHARE = 0.06;
const FOLLOWED_SHARE = 0.2;

export function distanceToFollowed({ isSailing, sailDistance, heroDistance, shipDistance }) {
  return isSailing ? sailDistance : Math.min(heroDistance ?? Infinity, shipDistance ?? Infinity);
}

// a far near plane keeps the depth of distant ground exact, but must never pass what the camera follows
export function nearPlane({ height, followedDistance, isSailing }) {
  const wanted = Math.min(height * HEIGHT_SHARE, followedDistance * FOLLOWED_SHARE);

  return isSailing ? clamp(wanted, 0.3, 12) : clamp(wanted, 0.12, 200);
}

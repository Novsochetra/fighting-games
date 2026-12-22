import { BOAT_KINDS } from '../../data/boats.js';
import { clamp } from '../../lib/math.js';

// how much of a boat's picture in the storm (`dusk` in BOAT_KINDS: that picture's kind, and how far she
// still has to go as it begins to show and once it is all that shows) lies over her own
export function duskShare({ kind, x, mooring }) {
  const { dusk } = BOAT_KINDS[kind];
  if (!dusk || mooring === undefined) {
    return 0;
  }

  const [none, all] = dusk.toGo;

  return clamp((none - (mooring - x)) / (none - all), 0, 1);
}

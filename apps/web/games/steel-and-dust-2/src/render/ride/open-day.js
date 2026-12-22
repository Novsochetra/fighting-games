import { clamp } from '../../lib/math.js';

// a light carried up under the open sky pales into it between two shares of its ride (`daylight`), so
// there is none of it left to go out at once as the ride ends
export function lightLeft(daylight, progress) {
  if (!daylight) {
    return 1;
  }

  const [from, to] = daylight;

  return 1 - clamp((progress - from) / (to - from), 0, 1);
}

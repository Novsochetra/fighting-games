import { shareOver } from '../../lib/math.js';

// how far, in columns, a storm has rolled over the sky as they walk (`rolls`: `[[offset, by], ...]`, offsets of the
// camera into the zone), even between two stops, so that what it is to hide is behind it by the time the next sky needs
// it gone
export function rolledBy({ rolls }, offset) {
  if (!rolls) {
    return 0;
  }

  const next = rolls.findIndex(([at]) => at > offset);
  if (next <= 0) {
    return next < 0 ? rolls[rolls.length - 1][1] : rolls[0][1];
  }

  const [from, to] = [rolls[next - 1], rolls[next]];

  return Math.round(from[1] + (to[1] - from[1]) * shareOver([from[0], to[0]], offset));
}

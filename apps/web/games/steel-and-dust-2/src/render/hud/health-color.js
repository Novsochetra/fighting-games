import { COLORS } from '../../art/colors.js';

// health runs mint, then amber, and blinks red at the last quarter
export function healthColor(fraction, tickCount) {
  if (fraction > 0.5) {
    return COLORS.mint;
  }

  if (fraction > 0.25) {
    return COLORS.amber;
  }

  return (tickCount >> 3) & 1 ? COLORS.red : COLORS.salmon;
}

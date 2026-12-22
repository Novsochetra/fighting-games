import { COLORS } from '../../art/colors.js';

const FLASH = 3;
const RIM = 18;

// a falling pier struck him at the tick `crushedAt`; he is flat white for no more than a blink, or
// what the blow does to him would not be seen
export function crushedLook({ crushedAt }, tickCount) {
  const since = tickCount - (crushedAt ?? -Infinity);
  if (since < FLASH) {
    return { tint: COLORS.white, rim: null };
  }

  return { tint: null, rim: since < RIM ? COLORS.gold : null };
}

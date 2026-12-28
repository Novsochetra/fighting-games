import { mixColors } from '../../../lib/color.js';
import { lerp, shareOver } from '../../../lib/math.js';

// a `tone` is a pair of colours, the sky's and the ground's
export function lightAt(table, phase, tones) {
  const found = table.findIndex(({ at }) => at >= phase);
  const next = Math.max(1, found < 0 ? table.length - 1 : found);
  const [before, after] = [table[next - 1], table[next]];
  const share = shareOver([before.at, after.at], phase);

  const { tone, ...numbers } = before;
  const sliding = Object.entries(numbers).map(([name, value]) => [
    name,
    lerp(value, after[name], share),
  ]);

  const [high, low] = tones[tone].map((color, i) => mixColors(color, tones[after.tone][i], share));

  return { ...Object.fromEntries(sliding), at: phase, high, low };
}

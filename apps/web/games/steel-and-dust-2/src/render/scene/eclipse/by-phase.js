import { mixColors } from '../../../lib/color.js';
import { shareOver } from '../../../lib/math.js';
import { biteOf } from './sun-phase.js';

// what the sun and its glow are coloured by the bite, between four looks
const LOOKS = [
  [0, 'whole'],
  [0.5, 'half'],
  [0.9, 'thread'],
  [1, 'black'],
];

function between(bite) {
  const next = Math.max(
    1,
    LOOKS.findIndex(([at]) => at >= bite),
  );
  const [[from, first], [to, second]] = [LOOKS[next - 1], LOOKS[next]];

  return { first, second, share: shareOver([from, to], bite) };
}

export function colorAt(table, phase) {
  const { first, second, share } = between(biteOf(phase));

  return mixColors(table[first], table[second], share);
}

export function colorsAt(table, phase) {
  const { first, second, share } = between(biteOf(phase));

  return table[first].map((color, i) => mixColors(color, table[second][i], share));
}

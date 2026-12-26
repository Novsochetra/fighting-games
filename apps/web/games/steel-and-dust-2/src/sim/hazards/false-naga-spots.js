import { bankOf } from '../bosses/false-naga-bank.js';
import { pavingOf } from '../bosses/false-naga-places.js';
import { heroNear } from '../coop/heroes.js';
import { clamp } from '../../lib/math.js';

// the spots lie this far apart, room to stand between, this far in from the ends of the stones, and no
// nearer before it than this: it spits forward only
const APART = 48;
const INSIDE = 14;
const AHEAD = 20;
const ASIDE = [0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6];

function stretchesBefore(game, { x, facing }) {
  const near = x + facing * AHEAD;
  const bank = bankOf(game);

  return [pavingOf(game), { left: bank.step, right: bank.right }]
    .map(({ left, right }) => [left + INSIDE, right - INSIDE])
    .map(([left, right]) =>
      facing > 0 ? [Math.max(left, near), right] : [left, Math.min(right, near)],
    )
    .filter(([left, right]) => left <= right);
}

const nearestTo = (x, stretches) =>
  stretches
    .map(([left, right]) => clamp(x, left, right))
    .reduce((best, spot) => (Math.abs(spot - x) < Math.abs(best - x) ? spot : best));

export function landings(game, boss, count) {
  const stretches = stretchesBefore(game, boss);
  const aim = nearestTo(heroNear(game, boss.x).x, stretches);
  const spots = ASIDE.map((aside) => Math.round(aim + aside * APART))
    .filter((x) => stretches.some(([left, right]) => x >= left - 1 && x <= right + 1))
    .slice(0, count)
    .sort((one, other) => Math.abs(one - boss.x) - Math.abs(other - boss.x));

  return Array.from({ length: count }, (_, i) => spots[i % spots.length]);
}

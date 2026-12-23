import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../config.js';
import { randomBetween } from '../../lib/math.js';
import { missionOf } from './mission.js';

const FLIES = 22;
const LIFE = 110;

// the fireflies over a court are startled up and away, out over the screen's edges, in the colours of
// the road's own; `left` is the court's left wall
export function startleFireflies(game, { left }) {
  const colors = PAINTED_THEMES[missionOf(game).theme]?.ambient?.fireflies;
  if (!colors) {
    return;
  }

  const middle = left + VIEW_WIDTH / 2;
  for (let i = 0; i < FLIES; i++) {
    const x = left + ((i + 0.5) / FLIES) * VIEW_WIDTH;
    game.particles.push({
      kind: 'firefly',
      x: x + randomBetween(-8, 8),
      y: randomBetween(90, 172),
      vx: Math.sign(x - middle) * randomBetween(1.2, 3),
      vy: -randomBetween(0.8, 2.2),
      phase: randomBetween(0, Math.PI * 2),
      life: LIFE,
      maxLife: LIFE,
      color: colors[0],
      halo: colors[1],
    });
  }
}

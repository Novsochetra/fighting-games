import { PRISM_HUNTER_COLORS } from '../../../art/hunter-colors.js';
import { randomBetween } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { addBurst } from '../../summons/bursts.js';

const { road, moss, heart, glow, glass } = PRISM_HUNTER_COLORS;

function chips(game, { x, y, count, spread = 12, up = 2, inks }) {
  for (let i = 0; i < count; i++) {
    game.particles.push({
      ...{ kind: 'chunk', color: inks[i % inks.length], life: randomBetween(18, 32) | 0 },
      ...{ x: x + randomBetween(-spread, spread), y: y - randomBetween(0, 5), maxLife: 32 },
      ...{ vx: randomBetween(-0.5, 0.5) * (1 + up * 0.4), vy: -randomBetween(up * 0.4, up) },
    });
  }
}

export const stoneChips = (game, at) => chips(game, { ...at, inks: road });
export const mossChips = (game, at) => chips(game, { ...at, inks: moss });
export const lightChips = (game, at) => chips(game, { ...at, inks: [glow, heart] });
export const glassChips = (game, at) => chips(game, { ...at, inks: [...glass, glow] });

export function pound(game, { x, floor }, { half, force }) {
  stoneChips(game, { x, y: floor, count: 4 + force * 2, spread: half, up: 2 + force * 0.4 });
  addBurst(game, { sprite: 'hunterLands', x, y: floor });
  shake(game, force, 10 + force * 2);
}

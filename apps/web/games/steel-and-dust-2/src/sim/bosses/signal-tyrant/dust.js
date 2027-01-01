import { SIGNAL_TYRANT_COLORS } from '../../../art/tyrant-colors.js';
import { randomBetween } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { addDust } from '../../fx/particles.js';

export const columnOver = ({ x, floor }, { half, tall }) => ({
  ...{ x: x - half, y: floor - tall },
  ...{ width: half * 2, height: tall },
});

export function chips(game, { x, y, count, spread = 12, up = 0, colors }) {
  const { stone } = SIGNAL_TYRANT_COLORS;
  const inks = colors ?? stone;
  for (let i = 0; i < count; i++) {
    game.particles.push({
      ...{ kind: 'chunk', color: inks[i % inks.length], life: randomBetween(18, 32) | 0 },
      ...{ x: x + randomBetween(-spread, spread), y: y - randomBetween(0, 5), maxLife: 32 },
      ...{ vx: randomBetween(-0.5, 0.5) * (1 + up * 0.4), vy: -randomBetween(up * 0.4, up) },
    });
  }
}

export function pound(game, { x, floor }, { half, force }) {
  chips(game, { x, y: floor, count: 6 + force * 2, spread: half, up: 2 + force * 0.4 });
  addDust(game, { x: x - half * 0.8, y: floor, count: 4 });
  addDust(game, { x: x + half * 0.8, y: floor, count: 4 });
  shake(game, force, 10 + force * 2);
}

export function lightChips(game, { x, y, count, spread = 6, up = 2 }) {
  const { glow, light } = SIGNAL_TYRANT_COLORS;
  chips(game, { x, y, count, spread, up, colors: [glow, light] });
}

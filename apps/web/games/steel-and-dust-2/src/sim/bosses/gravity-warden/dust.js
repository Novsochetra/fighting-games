import { GRAVITY_WARDEN_COLORS } from '../../../art/warden-colors.js';
import { randomBetween } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { addDust } from '../../fx/particles.js';

export const columnOver = ({ x, floor }, { half, tall }) => ({
  ...{ x: x - half, y: floor - tall },
  ...{ width: half * 2, height: tall },
});

export function pebbles(game, { x, y, count, spread = 12, up = 0 }) {
  const { stone } = GRAVITY_WARDEN_COLORS;
  for (let i = 0; i < count; i++) {
    game.particles.push({
      ...{ kind: 'chunk', color: stone[i % stone.length], life: randomBetween(18, 32) | 0 },
      ...{ x: x + randomBetween(-spread, spread), y: y - randomBetween(0, 5), maxLife: 32 },
      ...{ vx: randomBetween(-0.5, 0.5) * (1 + up * 0.4), vy: -randomBetween(up * 0.4, up) },
    });
  }
}

export function pound(game, { x, floor }, { half, force }) {
  pebbles(game, { x, y: floor, count: 6 + force * 2, spread: half, up: 2 + force * 0.4 });
  addDust(game, { x: x - half * 0.8, y: floor, count: 4 });
  addDust(game, { x: x + half * 0.8, y: floor, count: 4 });
  shake(game, force, 10 + force * 2);
}

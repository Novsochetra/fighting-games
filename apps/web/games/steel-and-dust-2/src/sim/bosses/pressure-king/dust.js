import { KING_COLORS } from '../../../art/king-colors.js';
import { WORLD_SIZE } from '../../../data/fx-sprites.js';
import { randomBetween } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { addDust, addSparks } from '../../fx/particles.js';
import { addBurst } from '../../summons/bursts.js';

const LONGEST = 34;

// bits of the dock's planks or of his plates, thrown up and falling
export function bits(game, { x, y, count, spread = 12, up = 2, of = 'planks' }) {
  const colors = KING_COLORS[of];
  for (let i = 0; i < count; i++) {
    game.particles.push({
      ...{ kind: 'chunk', color: colors[i % colors.length], maxLife: LONGEST },
      ...{ x: x + randomBetween(-spread, spread), y: y - randomBetween(0, 4) },
      ...{ vx: randomBetween(-0.6, 0.6) * (1 + up * 0.3), vy: -randomBetween(up * 0.4, up) },
      life: randomBetween(18, LONGEST) | 0,
    });
  }
}

// so much iron coming down on a wooden floor
export function pound(game, { x, floor }, { half, force }) {
  bits(game, { x, y: floor, count: 4 + force * 2, spread: half, up: 1.6 + force * 0.4 });
  addDust(game, { x: x - half, y: floor, count: 3, color: KING_COLORS.steam[2] });
  addDust(game, { x: x + half, y: floor, count: 3, color: KING_COLORS.steam[2] });
  shake(game, force, 8 + force * 2);
}

// steam let go, one painted cloud of it: it swells where it is and thins
export const puff = (game, { x, y }) =>
  addBurst(game, { sprite: 'kingPuff', x: Math.round(x), y: Math.round(y), scale: WORLD_SIZE });

export const hotSparks = (game, { x, y, count, speed = 2.6 }) =>
  addSparks(game, { x, y, count, color: KING_COLORS.glow, speed });

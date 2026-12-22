import { fxBetween } from './fx-random.js';
import { throwLump } from './rubble.js';

const CRUMBS = 11;
// how wide a loose block that names no size of its own is
const LOOSE = 24;

// `landedAt` starts the dust it rolls along the floor (render/scene/collapse-dust.js)
export function shedCrumbs(game, block) {
  const half = (block.size?.[0] ?? LOOSE) / 2;
  block.landedAt = game.tickCount;

  for (let i = 0; i < CRUMBS; i++) {
    const side = i % 2 ? 1 : -1;
    throwLump(game, {
      x: block.x + side * fxBetween(game, half * 0.4, half),
      y: block.floor - 2,
      vx: side * fxBetween(game, 0.5, 2.3),
      vy: -fxBetween(game, 1.2, 3.8),
      debris: 'brickDebris',
    });
  }
}

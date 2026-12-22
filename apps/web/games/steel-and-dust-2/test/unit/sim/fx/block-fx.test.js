import { describe, expect, it } from 'vitest';
import { shedCrumbs } from '../../../../src/sim/fx/block-fx.js';

const gameAt = (tickCount) => ({ tickCount, fxSeed: 7, particles: [] });

describe('what a block of footing sheds as it lands', () => {
  it('throws brick crumbs up and out to both sides and marks when it landed', () => {
    const [game, block] = [gameAt(90), { x: 140, floor: 184, size: [40, 32] }];
    shedCrumbs(game, block);
    const sides = game.particles.map(({ vx }) => Math.sign(vx));

    expect(block.landedAt).toBe(90);
    expect(game.particles.length).toBeGreaterThanOrEqual(8);
    expect(new Set(sides)).toEqual(new Set([-1, 1]));
    expect(game.particles.every(({ vy, kind }) => vy < 0 && kind === 'lump')).toBe(true);
  });

  it('starts them within the block, whatever its size', () => {
    const game = gameAt(5);
    shedCrumbs(game, { x: 672, floor: 168 });

    expect(game.particles.every(({ x }) => Math.abs(x - 672) <= 12)).toBe(true);
  });
});

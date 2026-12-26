import { describe, expect, it } from 'vitest';
import { flit, settle } from '../../../../src/render/scene/ambient/np-falls.js';

const leaf = { from: [100, 20], to: [110, 140], ticks: 600, stay: 300, every: 1000 };

describe('a leaf or a petal', () => {
  it('comes down swinging and comes to lie where it was to fall', () => {
    expect(settle(leaf, 0)).toMatchObject({ x: 100, y: 20 });
    expect(settle(leaf, 300).y).toBe(80);
    expect(settle(leaf, 600)).toMatchObject({ x: 110, y: 140, pose: 'lying', alpha: 1 });
  });

  it('drifts only on water', () => {
    expect(settle(leaf, 800).x).toBe(110);
    expect(settle({ ...leaf, floats: 12 }, 750).x).toBe(116);
  });

  it('thins out by whole steps, then is gone until its next turn', () => {
    const lying = Array.from({ length: 300 }, (_, tick) => settle(leaf, 600 + tick).alpha);

    expect(new Set(lying).size).toBe(3);
    expect(lying.at(-1)).toBeLessThan(0.5);
    expect(settle(leaf, 950)).toBeNull();
  });
});

const about = { x: 60, y: 90, reach: [20, 8], pace: 400 };

describe('a butterfly', () => {
  it('stays about its spot', () => {
    for (let tick = 0; tick < 2000; tick += 7) {
      const { x, y } = flit(about, tick);

      expect(Math.abs(x - 60)).toBeLessThanOrEqual(27);
      expect(Math.abs(y - 90)).toBeLessThanOrEqual(12);
    }
  });
});

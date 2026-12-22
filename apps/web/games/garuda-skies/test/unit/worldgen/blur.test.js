import { beforeAll, describe, expect, it } from 'vitest';
import { GRID } from '../../../src/config.js';
import { blur } from '../../../src/worldgen/blur.js';

describe('the blur of a whole map', () => {
  let soft;

  const at = (x, y) => soft[y * GRID + x];

  beforeAll(() => {
    const spike = new Float32Array(GRID * GRID);
    spike[0] = 25;
    soft = blur(spike, 2);
  });

  it('spreads a spike evenly over a square, round both edges', () => {
    for (const [x, y] of [
      [0, 0],
      [2, 2],
      [GRID - 2, GRID - 2],
      [GRID - 2, 2],
    ]) {
      expect(at(x, y)).toBeCloseTo(1, 5);
    }

    expect(at(3, 0)).toBeCloseTo(0, 5);
    expect(at(0, GRID - 3)).toBeCloseTo(0, 5);
  });

  it('keeps what there was, only spread out', () => {
    const total = soft.reduce((sum, value) => sum + value, 0);

    expect(total).toBeCloseTo(25, 3);
  });
});

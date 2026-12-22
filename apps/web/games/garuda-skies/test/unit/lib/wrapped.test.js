import { describe, expect, it } from 'vitest';
import { TILE } from '../../../src/config.js';
import { wrap } from '../../../src/lib/scalar.js';
import { offsetBetween } from '../../../src/lib/wrapped.js';

describe('distances on a land that repeats', () => {
  it('goes the short way over the seam, east and north, but never wraps height', () => {
    const offset = offsetBetween([TILE - 10, 100, 20], [15, 400, TILE - 30]);

    expect(offset).toEqual([25, 300, -50]);
  });

  it('is the same however many times either jet has flown round the world', () => {
    const near = offsetBetween([100, 0, 100], [400, 0, -200]);

    expect(offsetBetween([100 + TILE * 3, 0, 100 - TILE], [400, 0, -200 + TILE * 2])).toEqual(near);
  });

  it('wraps a negative number back into range', () => {
    expect(wrap(-1, TILE)).toBe(TILE - 1);
  });
});

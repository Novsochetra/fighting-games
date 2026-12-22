import { describe, expect, it } from 'vitest';
import { seededBetween } from '../../../../src/render/tiles/seeded-between.js';

describe('a number a seed picks from a range', () => {
  it('is any of the whole numbers from one end to the other, both among them', () => {
    const picked = Array.from({ length: 30 }, (_, seed) => seededBetween([5, 8], seed));

    expect(new Set(picked)).toEqual(new Set([5, 6, 7, 8]));
  });
});

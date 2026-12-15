import { describe, expect, it } from 'vitest';
import { isLowerHalf } from '../../../../src/render/tiles/auto-courses.js';
import { layerOf, piece } from '../../../support/text-layer.js';

describe('the courses of an autotiled column', () => {
  it('lines the joints up across a stair of half steps, a top off the grid half a course tall', () => {
    const stair = layerOf(`
      ..
      .#
      ##
      ##
      ##
    `);

    expect([2, 3, 4].map((row) => isLowerHalf(stair, 0, row))).toEqual([false, false, true]);
    expect([2, 3, 4].map((row) => isLowerHalf(stair, 1, row))).toEqual([true, false, true]);
    expect(piece(stair, 0, 2)).toEqual(['t', false]);
    expect(piece(stair, 0, 3)).toEqual(['c', false]);
  });

  it('ends a run of an odd number of rows on the lower half of its underside', () => {
    const slab = layerOf(`
      .....
      .###.
      .###.
      .###.
      .....
    `);

    expect([1, 2, 3].map((row) => isLowerHalf(slab, 2, row))).toEqual([false, true, true]);
    expect(piece(slab, 2, 2)).toEqual(['t', true]);
    expect(piece(slab, 2, 3)).toEqual(['b', true]);
  });
});

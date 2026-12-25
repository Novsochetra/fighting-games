import { describe, expect, it } from 'vitest';
import { rayThrough } from '../../../../src/land/cave/rays.js';
import { dot, size, unit } from '../../../../src/land/vectors.js';

const HOLE = { kind: 'sky', out: [0, 1, 0] };

describe('the sun through a hole', () => {
  it('comes straight in at noon', () => {
    const { way, power } = rayThrough(HOLE, [0, 1, 0]);
    expect(way).toEqual([0, 1, 0]);
    expect(power).toBe(1);
  });

  it('is bent down when the sun is low, so a shaft of light still stands under the hole', () => {
    const { way, power } = rayThrough(HOLE, unit([1, 0.3, 0]));
    expect(dot(way, HOLE.out)).toBeCloseTo(0.8, 6);
    expect(size(way)).toBeCloseTo(1, 6);
    expect(way[0]).toBeGreaterThan(0);
    expect(power).toBeGreaterThan(0.5);
  });

  it('is gone at night', () => {
    expect(rayThrough(HOLE, unit([1, -0.2, 0])).power).toBe(0);
    expect(rayThrough({ ...HOLE, kind: 'mouth' }, [0, -1, 0]).power).toBe(0);
  });
});

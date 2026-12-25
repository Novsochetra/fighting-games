import { describe, expect, it } from 'vitest';
import { modelOf } from '../../../../src/land/cave/decor-models.js';

const SOLID = ['rubble', 'spike', 'stump', 'crystal', 'mushroom', 'shelf'];

describe('the things that grow in a cave', () => {
  it.each(SOLID)('makes a %s whose every point is a number', (kind) => {
    const { position, normal, aTip } = modelOf(kind).attributes;
    expect(position.count % 3).toBe(0);
    expect(aTip.count).toBe(position.count);
    expect([...position.array, ...normal.array, ...aTip.array].every(Number.isFinite)).toBe(true);
  });

  it('leaves no holes in the side of a spike', () => {
    const sides = [6, 5];
    const rows = 4;
    const faces = modelOf('spike').attributes.position.count / 3;
    expect(faces).toBe(sides.reduce((sum, count) => sum + count * rows * 2, 0));
  });
});

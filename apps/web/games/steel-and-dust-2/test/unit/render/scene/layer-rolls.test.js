import { describe, expect, it } from 'vitest';
import { rolledBy } from '../../../../src/render/scene/layer-rolls.js';

const rolls = [
  [100, 0],
  [200, -60],
  [400, -20],
];

describe('a storm that goes with the camera', () => {
  it('rolls over the sky from stop to stop, and holds at either end', () => {
    const at = [0, 100, 150, 200, 300, 400, 900];

    expect(at.map((offset) => rolledBy({ rolls }, offset) + 0)).toEqual([
      0, 0, -30, -60, -40, -20, -20,
    ]);
  });

  it('stays where it is without stops of its own', () => {
    expect(rolledBy({}, 150)).toBe(0);
  });
});

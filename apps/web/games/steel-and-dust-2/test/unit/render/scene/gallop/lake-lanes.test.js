import { describe, expect, it } from 'vitest';
import { LAKE_LANES } from '../../../../../src/data/gallop-scenery.js';
import { lanesOf } from '../../../../../src/render/scene/gallop/lake-lanes.js';

describe('the lake behind the raft', () => {
  it('goes by in lanes, each quicker the nearer it lies, the last as quick as the raft', () => {
    const lanes = lanesOf(LAKE_LANES);
    const paces = lanes.map(({ pace }) => pace);

    expect(paces).toEqual([...paces].sort((first, second) => first - second));
    expect(paces[0]).toBeLessThan(0.1);
    expect(paces.at(-1)).toBeGreaterThan(0.9);
    expect(paces.at(-1)).toBeLessThanOrEqual(1);
  });

  it('has a lane for every row from the far shore to the raft', () => {
    const lanes = lanesOf(LAKE_LANES);
    for (let i = 1; i < lanes.length; i++) {
      expect(lanes[i].top).toBe(lanes[i - 1].top + lanes[i - 1].height);
    }

    expect(lanes[0].top).toBe(LAKE_LANES.horizon + 1);
  });
});

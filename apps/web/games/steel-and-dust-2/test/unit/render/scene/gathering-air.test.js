import { describe, expect, it } from 'vitest';
import { gatheredAir, risingAir } from '../../../../src/render/scene/gathering-air.js';

const still = { kind: 'gusts', count: 14 };
const leaves = { kind: 'leaves', count: 10, gathers: [100, 200] };
const dust = { kind: 'mist', alpha: 0.6, gathers: [100, 200] };

describe('air that gathers along the road', () => {
  it('is not there before its stretch, and whole from its end on', () => {
    expect(gatheredAir([leaves, dust], 40)).toMatchObject([{ count: 0 }, { alpha: 0 }]);
    expect(gatheredAir([leaves, dust], 260)).toMatchObject([{ count: 10 }, { alpha: 0.6 }]);
  });

  it('is half there half way, and leaves the rest of the air alone', () => {
    const [same, half, haze] = gatheredAir([still, leaves, dust], 150);
    expect(same).toBe(still);
    expect(half.count).toBe(5);
    expect(haze.alpha).toBeCloseTo(0.3);
  });
});

describe('the air after a fight', () => {
  it('rises from nothing to all of it', () => {
    expect(risingAir([leaves, dust], 0)).toMatchObject([{ count: 0 }, { alpha: 0 }]);
    expect(risingAir([leaves, dust], 0.5)).toMatchObject([{ count: 5 }, { alpha: 0.3 }]);
    expect(risingAir([leaves, dust], 1)).toEqual([leaves, dust]);
  });

  it('comes in piece by piece where it is made of pictures that play', () => {
    const lamps = { kind: 'loops', loops: [{ x: 4 }, { x: 9, alpha: 0.5 }] };
    expect(risingAir([lamps], 0.5)).toEqual([
      {
        kind: 'loops',
        loops: [
          { x: 4, alpha: 0.5 },
          { x: 9, alpha: 0.25 },
        ],
      },
    ]);
  });
});

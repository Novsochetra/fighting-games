import { describe, expect, it } from 'vitest';
import { TIDE, tideBulge, tideReach } from '../../../../src/render/scene/ambient/fog-tide-shape.js';

const beat = { period: 1500, hold: 600 };

describe('the fog tide', () => {
  it('rolls in eased out, holds, rolls back and stays out until its next beat', () => {
    expect(tideReach(beat, 0)).toBe(0);

    const halfIn = tideReach(beat, TIDE.warn + TIDE.roll / 2);
    expect(halfIn).toBeGreaterThan(0.5);
    expect(halfIn).toBeLessThan(1);
    expect(tideReach(beat, TIDE.warn + TIDE.roll + 300)).toBe(1);

    const goingBack = TIDE.warn + TIDE.roll + beat.hold + TIDE.back / 2;
    expect(tideReach(beat, goingBack)).toBeCloseTo(0.5, 5);
    expect(tideReach(beat, TIDE.warn + TIDE.roll + beat.hold + TIDE.back + 10)).toBe(0);
    expect(tideReach(beat, beat.period + 300)).toBe(tideReach(beat, 300));
  });

  it('starts its beat later by its offset', () => {
    expect(tideReach({ ...beat, offset: -200 }, 200 + TIDE.warn + TIDE.roll + 10)).toBe(1);
  });

  it('billows its front in round lobes a few pixels about its line, never a step between rows', () => {
    const bulges = Array.from({ length: 216 }, (_, row) => tideBulge(row, 0));
    expect(Math.max(...bulges.map(Math.abs))).toBeLessThanOrEqual(16);
    expect(new Set(bulges).size).toBeGreaterThan(10);
    expect(bulges.every((bulge, row) => row === 0 || Math.abs(bulge - bulges[row - 1]) <= 2)).toBe(
      true,
    );
    expect(tideBulge(3, 30)).not.toBe(tideBulge(3, 90));
  });
});

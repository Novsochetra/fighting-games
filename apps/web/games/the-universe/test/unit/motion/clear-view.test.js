import { describe, expect, it } from 'vitest';
import { clearShare } from '../../../src/motion/clear-view.js';

const EYES = [0, 1001.7, 0];
const FLAT = () => 1000;
const cliffAt = (far) => (spot) => (spot[0] < -far ? 1040 : 1000);

describe('the way from the eyes to the camera', () => {
  it('is clear over flat land, even with the camera under it', () => {
    expect(clearShare(EYES, [-10, 1004, 0], FLAT)).toBe(1);
    expect(clearShare(EYES, [-8, 995, 0], FLAT)).toBe(1);
  });

  it('is clear up a gentle slope, which only lifts the camera', () => {
    expect(clearShare(EYES, [-10, 1002, 0], (spot) => 1000 - spot[0] * 0.3)).toBe(1);
  });

  it('ends before a cliff', () => {
    const share = clearShare(EYES, [-10, 1004, 0], cliffAt(5));
    expect(share).toBeGreaterThan(0.3);
    expect(share).toBeLessThanOrEqual(0.5);
  });
});

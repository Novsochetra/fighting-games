import { describe, expect, it } from 'vitest';
import {
  dipDistance,
  dipHeight,
  easeDip,
  wantsUnderView,
} from '../../../src/motion/dive-camera.js';

const SEA = { sea: 1000, floor: 950 };

describe('the camera at the water', () => {
  it('stays above the sea while the astronaut floats', () => {
    expect(dipHeight(999.8, { ...SEA, dip: 0 })).toBe(1000.5);
    expect(dipHeight(1012, { ...SEA, dip: 0 })).toBe(1012);
  });

  it('goes under with a diver, and comes close', () => {
    expect(dipHeight(1004, { ...SEA, dip: 1 })).toBe(999.5);
    expect(dipDistance(15, 1)).toBe(6.5);
    expect(dipDistance(3, 1)).toBe(3);
  });

  it('never goes into the sea floor', () => {
    expect(dipHeight(940, { ...SEA, dip: 1 })).toBe(950);
  });

  it('leaves a far view of the coast alone', () => {
    expect(wantsUnderView(true, 300)).toBe(false);
    expect(wantsUnderView(true, 15)).toBe(true);
    expect(wantsUnderView(false, 15)).toBe(false);
  });

  it('moves between the two in under a second', () => {
    let dip = 0;
    for (let i = 0; i < 50; i++) {
      dip = easeDip(dip, true, 1 / 60);
    }

    expect(dip).toBeGreaterThan(0.95);
  });
});

import { describe, expect, it } from 'vitest';
import { EYE_HEIGHT, heightsOf } from '../../../src/motion/heights.js';

describe('the heights of the astronaut', () => {
  it('start at the feet, on land', () => {
    const { height, aboveSea } = heightsOf({ eyes: 1010 + EYE_HEIGHT, floor: 1010, sea: 1000 });

    expect(height).toBeCloseTo(0);
    expect(aboveSea).toBeCloseTo(10 + EYE_HEIGHT);
  });

  it('start at the waves over the sea, and count the depth below them', () => {
    expect(heightsOf({ eyes: 1030, floor: 900, sea: 1000 }).height).toBeCloseTo(30 - EYE_HEIGHT);
    expect(heightsOf({ eyes: 980, floor: 900, sea: 1000 }).depth).toBe(20);
  });

  it('are far from any sea on a dry world', () => {
    expect(heightsOf({ eyes: 1010, floor: 1000, sea: 0 }).aboveSea).toBe(Infinity);
  });
});

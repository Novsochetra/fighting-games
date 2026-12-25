import { describe, expect, it } from 'vitest';
import { airPose, stridePace } from '../../../src/motion/stride.js';

describe('the pose off the ground', () => {
  it('is full in the air, slight in the water and none on foot', () => {
    expect(airPose({ isSwimming: false, isFlying: true })).toBe(1);
    expect(airPose({ isSwimming: true, isFlying: true })).toBeLessThan(0.5);
    expect(airPose({ isSwimming: false, isFlying: false })).toBe(0);
  });
});

describe('the pace of the stride', () => {
  it('grows with the speed', () => {
    expect(stridePace(6, false)).toBeGreaterThan(stridePace(2, false));
  });

  it('stops with a walker, but a swimmer treads water', () => {
    expect(stridePace(0, false)).toBe(0);
    expect(stridePace(0, true)).toBeGreaterThan(0);
  });
});

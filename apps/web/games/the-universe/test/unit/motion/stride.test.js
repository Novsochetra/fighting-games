import { describe, expect, it } from 'vitest';
import { airPose, legRoom, stridePace } from '../../../src/motion/stride.js';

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

describe('the room the legs leave the jets', () => {
  it('is whole with the legs together and none at a run', () => {
    expect(legRoom(0)).toBe(1);
    expect(legRoom(0.3)).toBeCloseTo(0.5);
    expect(legRoom(1.25)).toBe(0);
  });
});

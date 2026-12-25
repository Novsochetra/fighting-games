import { describe, expect, it } from 'vitest';
import { lampPower, lightAtDepth, torchTilt } from '../../../src/motion/lamp.js';

const NOON = { isOn: true, sunUp: 0.9, depth: 0 };

describe('the lamp', () => {
  it('sleeps by day and shines at night', () => {
    expect(lampPower(NOON)).toBe(0);
    expect(lampPower({ ...NOON, sunUp: -0.5 })).toBeGreaterThan(1);
  });

  it('shines under water at any hour', () => {
    expect(lampPower({ ...NOON, depth: 5 })).toBeGreaterThan(1);
  });

  it('shines in the dark of a cave by day', () => {
    expect(lampPower({ ...NOON, shade: 1 })).toBeGreaterThan(1);
    expect(lampPower({ ...NOON, shade: 0.2 })).toBe(0);
  });

  it('stays dark once the player turns it off', () => {
    expect(lampPower({ isOn: false, sunUp: -1, depth: 20 })).toBe(0);
  });

  it('finds the sea darker the deeper it goes, and never quite black', () => {
    expect(lightAtDepth(-3)).toBe(1);
    expect(lightAtDepth(20)).toBeLessThan(lightAtDepth(5));
    expect(lightAtDepth(500)).toBeGreaterThan(0.1);
  });
});

describe('the way the torch points', () => {
  it('is where the eyes look, through the eyes of the astronaut', () => {
    expect(torchTilt({ pitch: 0.7, swim: false, isFirst: true })).toBe(0.7);
  });

  it('is a little down on foot, and along the way of a swimmer', () => {
    expect(torchTilt({ pitch: 0.2, swim: false, isFirst: false })).toBeLessThan(0);
    expect(torchTilt({ pitch: -1.2, swim: true, isFirst: false })).toBeLessThan(-0.5);
  });
});

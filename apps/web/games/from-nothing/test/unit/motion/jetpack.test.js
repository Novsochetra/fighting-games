import { describe, expect, it } from 'vitest';
import { landedState, switchedJetpack } from '../../../src/motion/jetpack.js';

describe('the jetpack', () => {
  it('kicks up as it starts, and lets go as it stops', () => {
    const flying = switchedJetpack({ fly: false });
    expect(flying.fly).toBe(true);
    expect(flying.vy).toBeGreaterThan(0);

    expect(switchedJetpack({ fly: true })).toEqual({ fly: false, vy: 0 });
  });

  it('stands on the ground after a landing, and sinks a little into water', () => {
    expect(landedState('ground')).toEqual({ fly: false, grounded: true, vy: 0 });

    const inWater = landedState('water');
    expect(inWater).toMatchObject({ fly: false, grounded: false });
    expect(inWater.vy).toBeLessThan(0);
  });
});

import { describe, expect, it } from 'vitest';
import { climbSpeed, flyStep, jetThrust } from '../../../src/motion/fly.js';

const AIR = { ground: 1000, water: 0, ceiling: 1500, lift: 0, boost: 1, dt: 1 / 60 };

function fly(from, air, seconds) {
  let state = { radius: from, rise: 0, touched: null };

  for (let i = 0; i < seconds * 60 && !state.touched; i++) {
    state = flyStep(state, { ...AIR, ...air });
  }

  return state;
}

describe('flying up and down', () => {
  it('goes up while the player holds up, and stops soon after', () => {
    const high = fly(1010, { lift: 1 }, 2);
    expect(high.radius).toBeGreaterThan(1035);

    const after = flyStep({ ...high, rise: 0.01 }, AIR);
    expect(after.radius).toBeCloseTo(high.radius, 2);
  });

  it('goes down while the player holds down, and lands softly', () => {
    const landed = fly(1040, { lift: -1 }, 20);

    expect(landed).toEqual({ radius: 1000, rise: 0, touched: 'ground' });
  });

  it('comes down on the water where the sea lies over the ground', () => {
    expect(fly(1040, { lift: -1, water: 1010 }, 20).touched).toBe('water');
  });

  it('stays at the ceiling, and never lands without being asked', () => {
    expect(fly(1490, { lift: 1 }, 5).radius).toBe(1500);
    expect(fly(1000, {}, 2).touched).toBe(null);
  });

  it('climbs faster from higher up', () => {
    expect(climbSpeed(200)).toBeGreaterThan(climbSpeed(5) * 3);
  });
});

describe('the jet', () => {
  it('burns hardest to climb and least to sink', () => {
    expect(jetThrust(1)).toBeGreaterThan(jetThrust(0));
    expect(jetThrust(0)).toBeGreaterThan(jetThrust(-1));
    expect(jetThrust(-1)).toBeGreaterThan(0);
  });
});

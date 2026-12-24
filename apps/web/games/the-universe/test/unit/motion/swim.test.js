import { describe, expect, it } from 'vitest';
import { isUnderWater, swimLean, swimStep, swimTilt } from '../../../src/motion/swim.js';

const SEA = { sea: 1000, floor: 960, lift: 0, dt: 1 / 60 };

function swim(state, water, seconds) {
  let now = state;

  for (let i = 0; i < seconds * 60; i++) {
    now = swimStep(now, { ...SEA, ...water, time: i / 60 });
  }

  return now;
}

const FLOATING = { radius: 1000.35, rise: 0 };

describe('swimming', () => {
  it('floats with the eyes above the waves when nothing is pressed', () => {
    const { radius } = swim(FLOATING, {}, 5);

    expect(Math.abs(radius - 1000.35)).toBeLessThan(0.1);
    expect(isUnderWater(radius, SEA.sea)).toBe(false);
  });

  it('dives down from the surface while down is held', () => {
    const { radius } = swim(FLOATING, { lift: -1 }, 2);

    expect(radius).toBeLessThan(990);
    expect(isUnderWater(radius, SEA.sea)).toBe(true);
  });

  it('holds its depth when the player lets go', () => {
    const deep = swim(FLOATING, { lift: -1 }, 2);
    const later = swim(deep, {}, 4);

    expect(Math.abs(later.radius - deep.radius)).toBeLessThan(1);
  });

  it('comes back up to the surface while up is held, and stays there', () => {
    const { radius } = swim({ radius: 980, rise: 0 }, { lift: 1 }, 6);

    expect(Math.abs(radius - 1000.35)).toBeLessThan(0.1);
  });

  it('never goes through the sea floor', () => {
    expect(swim(FLOATING, { lift: -1 }, 30)).toEqual({ radius: 960, rise: 0 });
  });

  it('goes deeper after a fall from high up than after a small one', () => {
    const deepest = (rise) => {
      let now = { radius: 1000, rise };
      let low = now.radius;
      for (let i = 0; i < 120; i++) {
        now = swimStep(now, { ...SEA, time: 0 });
        low = Math.min(low, now.radius);
      }

      return low;
    };

    expect(deepest(-20)).toBeLessThan(deepest(-5) - 2);
  });

  it('swims level under the usual camera, and follows it when the player tips it', () => {
    expect(swimTilt(-0.25, true)).toBeCloseTo(0);
    expect(swimTilt(-1, true)).toBeLessThan(-0.6);
    expect(swimTilt(0.3, true)).toBeGreaterThan(0.4);
    expect(swimTilt(-0.5, false)).toBe(-0.5);
  });
});

describe('the body of a swimmer', () => {
  it('stands up in the water while still, and lies along the way at speed', () => {
    const level = { climb: 0, isUnder: true };

    expect(swimLean(level, 0)).toBeLessThan(0.5);
    expect(swimLean(level, 7)).toBeCloseTo(1.5);
  });

  it('points down to dive and up to rise', () => {
    const leanAt = (climb) => swimLean({ climb, isUnder: true }, 7);

    expect(leanAt(-0.8)).toBeGreaterThan(leanAt(0));
    expect(leanAt(0.8)).toBeLessThan(leanAt(0));
  });
});

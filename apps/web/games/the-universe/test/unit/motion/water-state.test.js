import { describe, expect, it } from 'vitest';
import { breathEffort, splashStrength, waterState } from '../../../src/motion/water-state.js';

const DRY = { swim: false, under: false };
const FLOATING = { swim: true, under: false };
const DIVING = { swim: true, under: true };
const stateAt = (radius, isSwimming = true) =>
  waterState({}, { isSwimming, radius, sea: 1000, distance: 9, dt: 1 });

describe('the state in the water', () => {
  it('knows a floater from a diver', () => {
    expect(stateAt(1000.3)).toMatchObject(FLOATING);
    expect(stateAt(990)).toMatchObject(DIVING);
  });

  it('is never under water without swimming', () => {
    expect(stateAt(990, false)).toMatchObject({ ...DRY, dip: 0 });
  });

  it('takes the camera down with the diver', () => {
    expect(stateAt(990).dip).toBeGreaterThan(0);
    expect(stateAt(1000.3).dip).toBe(0);
  });
});

describe('a splash', () => {
  it('comes with going in and with coming up, and at no other time', () => {
    expect(splashStrength(DRY, FLOATING, -5)).toBeGreaterThan(0);
    expect(splashStrength(DIVING, FLOATING, 5)).toBeGreaterThan(0);
    expect(splashStrength(FLOATING, DIVING, -5)).toBe(0);
    expect(splashStrength(DIVING, DIVING, -5)).toBe(0);
    expect(splashStrength(FLOATING, DRY, 5)).toBe(0);
  });

  it('grows with the fall, up to a limit', () => {
    const fallAt = (rise) => splashStrength(DRY, FLOATING, rise);

    expect(fallAt(-8)).toBeGreaterThan(fallAt(-3));
    expect(fallAt(-900)).toBe(fallAt(-90));
  });
});

describe('the breath of a diver', () => {
  it('is faster at speed', () => {
    expect(breathEffort(0)).toBeGreaterThan(0);
    expect(breathEffort(8)).toBeGreaterThan(breathEffort(1));
  });
});

import { describe, expect, it } from 'vitest';
import {
  rideDirection,
  riderDrift,
  riderFloor,
  rideProgress,
} from '../../../../src/sim/stage/ride-motion.js';

const ride = (time, extra = {}) => ({
  kind: 'lift',
  time,
  length: 200,
  brace: 20,
  from: { floor: 168, screenX: 288 },
  to: { floor: 136, screenX: 80 },
  ...extra,
});

describe('a ride on its way', () => {
  it('stands still while it braces, then climbs smoothly to the end', () => {
    const shares = Array.from({ length: 201 }, (_, time) => rideProgress(ride(time)));

    expect(shares.slice(0, 21).every((share) => share === 0)).toBe(true);
    expect(shares[200]).toBeCloseTo(1, 9);
    shares.slice(1).forEach((share, i) => expect(share).toBeGreaterThanOrEqual(shares[i]));
  });

  it('moves as fast in its middle as its ease lets it, and a fall gathers speed sooner', () => {
    const lift = rideProgress(ride(40)) - rideProgress(ride(39));
    const fall =
      rideProgress(ride(40, { kind: 'fall' })) - rideProgress(ride(39, { kind: 'fall' }));

    expect(fall).toBeGreaterThan(lift);
  });

  it('takes the heroes feet from floor to floor, by way of the height they ride at', () => {
    expect(riderFloor(ride(0))).toBe(168);
    expect(riderFloor(ride(200))).toBe(136);
    expect(riderFloor(ride(110, { midFloor: 120 }))).toBe(120);
    expect(riderFloor(ride(200, { midFloor: 120 }))).toBe(136);
  });

  it('drifts the heroes across the screen to where they land', () => {
    expect(riderDrift(ride(0))).toBe(208);
    expect(riderDrift(ride(200))).toBe(0);
  });
});

describe('the way a ride scrolls its picture', () => {
  it('down past a lift that climbs, and up past a fall or a lift that goes down', () => {
    expect(rideDirection(ride(0))).toBe(1);
    expect(rideDirection(ride(0, { kind: 'fall' }))).toBe(-1);
    expect(rideDirection(ride(0, { down: true }))).toBe(-1);
  });
});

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

  it('lies still at its end for as long as it `rests`', () => {
    const resting = (time) => rideProgress(ride(time, { rests: 30 }));

    expect(resting(169)).toBeLessThan(1);
    expect([170, 185, 200].map(resting)).toEqual([1, 1, 1]);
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

describe('a ride that crosses the screen only part of the way', () => {
  const between = (time) => riderDrift(ride(time, { driftOver: [0.25, 0.75] }));

  it('goes straight up out of the zone left and into the zone ahead, and eases between', () => {
    const drifts = Array.from({ length: 201 }, (_, time) => between(time));

    expect(between(40)).toBe(208);
    expect(between(180)).toBe(0);
    expect(between(110)).toBe(104);
    drifts.slice(1).forEach((drift, i) => expect(drift).toBeLessThanOrEqual(drifts[i]));
  });
});

import { describe, expect, it } from 'vitest';
import { distanceToFollowed, nearPlane } from '../../src/motion/near-plane.js';

// the astronaut vanished in high flight, as the near plane went past them at 250 m up
describe('the near plane in high flight', () => {
  it.each([2, 60, 298, 718, 3000])('stays in front of the astronaut at %i m', (height) => {
    expect(nearPlane({ height, followedDistance: 15, isSailing: false })).toBeLessThan(15 / 2);
  });

  it('stays in front of the ship too', () => {
    expect(nearPlane({ height: 5000, followedDistance: 30, isSailing: true })).toBeLessThan(30 / 2);
  });

  it.each([
    ['the astronaut alone', { heroDistance: 15 }, 15],
    ['the nearer of the astronaut and the ship', { heroDistance: 15, shipDistance: 8 }, 8],
    ['the ship they fly in', { isSailing: true, sailDistance: 30, heroDistance: 15 }, 30],
    ['nothing', {}, Infinity],
  ])('follows %s', (_, seen, distance) => {
    const nothing = { isSailing: false, sailDistance: 30, heroDistance: null, shipDistance: null };

    expect(distanceToFollowed({ ...nothing, ...seen })).toBe(distance);
  });

  it('is as far as it can be when nothing is followed', () => {
    expect(nearPlane({ height: 1000, followedDistance: Infinity, isSailing: false })).toBe(60);
  });
});

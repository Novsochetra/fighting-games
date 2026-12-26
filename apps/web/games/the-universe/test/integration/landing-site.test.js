import { describe, expect, it } from 'vitest';
import { landingSpots } from '../../src/land/ridge/roads.js';
import { findSite } from '../../src/motion/landing/find-site.js';
import { Quaternion, Vector3 } from '../../src/vendor/three/three.module.min.js';
import { ridgeWorld } from '../support/ridge-world.js';

const { planet, ridges, ground } = ridgeWorld();
const SUN = new Vector3(0.3, 0.9, 0.2).normalize();
const heightOf = (...at) => ground(at);

const world = {
  planet: { ...planet, i: 0 },
  life: null,
  view: { seaR: 0, height: heightOf, settleRidges() {}, ridge: { ridges } },
};
const spots = landingSpots(ridges).map((spot) => new Vector3(...spot));

function siteFrom(high) {
  const from = SUN.clone().multiplyScalar(planet.radius * (1 + high));

  return findSite(world, { way: { from, turn: new Quaternion() }, sun: SUN });
}

describe('the search for a place to land on a world with ridges', () => {
  it('ends at a road by a cave from far out, off to the side of the ship', () => {
    const site = siteFrom(3);

    expect(Math.min(...spots.map((spot) => spot.angleTo(site)))).toBeLessThan(1e-6);
    expect(site.angleTo(SUN)).toBeGreaterThan(0.12);
  });

  it('stays near a ship that is low', () => {
    expect(siteFrom(0.03).angleTo(SUN)).toBeLessThan(0.25);
  });
});

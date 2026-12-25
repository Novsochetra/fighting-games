import { describe, expect, it } from 'vitest';
import { crestTop, flankShare, ridgeAt } from '../../../../src/land/ridge/lift.js';
import { caveHubs, landingSpots } from '../../../../src/land/ridge/roads.js';
import { along, apart, unit } from '../../../../src/land/vectors.js';
import { aimsAround, ridgeWorld } from '../../../support/ridge-world.js';

const world = ridgeWorld();
const liftAt = (aim) => ridgeAt(world.ridges, aim, world.ground(aim));

describe('the flank of a ridge', () => {
  it('is whole on the road, steep beside it and gone far away', () => {
    expect(flankShare(-5)).toBe(1);
    expect(flankShare(13)).toBeLessThan(0.45);
    expect(flankShare(200)).toBe(0);
  });

  it('passes through the four heights of its crest', () => {
    const tops = [0.5, 0.2, 0.4, 0.9];
    tops.forEach((top, i) => expect(crestTop(tops, i / 3)).toBeCloseTo(top, 9));
  });
});

describe('the lift of the land', () => {
  it('has no jumps, so nobody falls through a seam', () => {
    const step = 0.05 / world.planet.radius;
    aimsAround(4000).forEach((aim) => {
      const beside = unit(along(aim, unit([aim[1], -aim[0], 0.01]), step));
      const rise = Math.abs(liftAt(aim).lift - liftAt(beside).lift) * world.planet.relief;
      expect(rise).toBeLessThan(1.5);
    });
  });

  it('raises the roads over the land round them', () => {
    const onRoad = aimsAround(6000)
      .map(liftAt)
      .filter(({ path }) => path < 2);
    const higher = onRoad.filter(({ lift }) => lift * world.planet.relief > 10);
    expect(onRoad.length).toBeGreaterThan(20);
    expect(higher.length).toBeGreaterThan(onRoad.length * 0.6);
  });

  it('melts away on a world of magma', () => {
    const { ridges, ground } = ridgeWorld({ magma: 1 });
    const lifts = aimsAround(1500).map((aim) => Math.abs(ridgeAt(ridges, aim, ground(aim)).lift));
    expect(Math.max(...lifts)).toBeLessThan(0.02);
  });
});

describe('the hubs with a cave', () => {
  it('stand on a road, and so do the places to land near them', () => {
    const hubs = caveHubs(world.ridges);
    const spots = landingSpots(world.ridges);
    expect(hubs.length).toBeGreaterThan(3);
    expect(spots.length).toBeGreaterThanOrEqual(hubs.length);
    [...hubs.map(({ at }) => at), ...spots].forEach((aim) => {
      expect(liftAt(aim).path).toBeLessThan(4);
    });
  });
});

describe('the places to land', () => {
  it('are some steps along each road, not on the hub over the cave', () => {
    const { network } = world.ridges;
    const spots = landingSpots(world.ridges);
    const roads = caveHubs(world.ridges).flatMap(({ at, links }) =>
      links.map(({ link }) => ({ at, long: link.length * network.radius })),
    );
    expect(spots).toHaveLength(roads.length);
    roads.forEach(({ at, long }, i) => {
      const far = apart(at, spots[i]) * network.radius;
      expect(Math.abs(far - Math.min(44, long))).toBeLessThan(16);
    });
  });
});

describe('the crest of a ridge', () => {
  it('is never too steep to walk between two hubs on land', () => {
    const { network, crests } = world.ridges;
    const steeps = network.links
      .map(({ length }, i) => ({ long: length * network.radius, ...crests[i] }))
      .filter(({ life }) => life === 1)
      .map(({ tops, long }) => (Math.abs(tops[3] - tops[0]) * world.planet.relief) / long);
    expect(steeps.length).toBeGreaterThan(20);
    expect(Math.max(...steeps)).toBeLessThan(0.55);
  });
});

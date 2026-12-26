import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { causticArch } from '../../../src/data/backdrops/neak-pean-air-water.js';
import { MISSIONS } from '../../../src/data/missions/index.js';

const { drowned, dress } = PAINTED_BACKDROPS.neakPean;
const mission = MISSIONS.find(({ theme }) => theme === 'neakPean');
const scenes = Object.entries(drowned);
// the floor's strip lies on bare silt at these columns
const SILT = 128;
// where the stones the Edge's land stands on give way to the lake
const LANDS_END = -42;

describe('what lies under the clear water of Neak Pean', () => {
  it('is set for each of its scenes', () => {
    expect(Object.keys(drowned).sort()).toEqual(mission.zones.map(({ scene }) => scene).sort());
  });

  it('names only pieces of its dressing', () => {
    for (const [scene, { things = [] }] of scenes) {
      for (const [, name] of things) {
        expect(dress, `${scene}: ${name}`).toHaveProperty(name);
      }
    }
  });

  it('has no floor that ends upright in the open', () => {
    const ends = scenes.flatMap(([, { floor }]) => floor?.spans.flat() ?? []);
    expect(ends.length).toBeGreaterThan(0);
    expect(ends.filter((end) => end % SILT)).toEqual([]);
  });

  it('begins at the Edge under the land, not in the open lake beside the stair', () => {
    expect(drowned.edge.floor.spans[0][0]).toBeLessThan(LANDS_END);
  });

  it('has a few fish in every scene, never more than four together, over the foot of the screen', () => {
    for (const [scene, { shoals }] of scenes) {
      expect(shoals.length, scene).toBeGreaterThan(0);
      for (const { count, y } of shoals) {
        expect(count, scene).toBeGreaterThanOrEqual(3);
        expect(count, scene).toBeLessThanOrEqual(4);
        expect(y, scene).toBeLessThan(212);
      }
    }
  });

  it('has no two shoals of one shape side by side', () => {
    for (const [scene, { shoals }] of scenes) {
      const byPlace = [...shoals].sort((one, two) => one.x[0] - two.x[0]);
      byPlace.slice(1).forEach(({ shape = 0 }, i) => {
        expect(shape, scene).not.toBe(byPlace[i].shape ?? 0);
      });
    }
  });
});

describe('the water’s light under an arch', () => {
  it('lies on the stones over its edge, not on the open air below', () => {
    const { y } = causticArch(0, 32);
    expect(y).toBeLessThan(184 - 32);
  });
});

import { describe, expect, it } from 'vitest';
import { POOLS_AIR } from '../../../src/data/backdrops/neak-pean-air-pools.js';
import { NEAK_PEAN_POOLS_DECKS } from '../../../src/data/backdrops/neak-pean-decks-pools.js';
import {
  POOLS_GROUND,
  POOLS_PLATFORMS,
} from '../../../src/data/missions/specs/25-neak-pean-pools-ground.js';
import { FOUR_POOLS } from '../../../src/data/missions/specs/25-neak-pean-pools.js';

const ROAD_ROW = 184;
const HEADROOM = 48;
const HALF_FISH = 12;

const riseAt = (x) => POOLS_GROUND.findLast(([corner]) => x >= corner)[1];
const columnsOf = (from, to) => Array.from({ length: to - from }, (_, i) => from + i);
// a pool that fills again is given the level of each of the zone's waves
const fullOf = ([, , level]) => [level].flat().at(-1);
const basinAt = (x) => FOUR_POOLS.flood.basins.find(([from, to]) => x >= from && x < to);

describe('the ground of the Four Pools', () => {
  it('leaves a hero room to walk under every roof', () => {
    for (const { at, width, top, kind } of POOLS_PLATFORMS.filter(({ roof }) => roof)) {
      const under = columnsOf(at, at + width).map(riseAt);
      expect(top - Math.max(...under.filter((rise) => rise < top)), kind).toBeGreaterThanOrEqual(
        HEADROOM,
      );
    }
  });

  it('has a picture for every deck', () => {
    for (const { kind } of POOLS_PLATFORMS) {
      expect(NEAK_PEAN_POOLS_DECKS, kind).toHaveProperty(kind);
    }
  });
});

describe('the water of the Four Pools', () => {
  it('floats every leaf and lamp inside a pool', () => {
    for (const [x, name] of FOUR_POOLS.flood.floats) {
      expect(basinAt(x), `${name} at ${x}`).toBeDefined();
    }
  });

  it('keeps every fish in a pool that is full or fills again, over its bed and clear of its steps', () => {
    const swims = POOLS_AIR.ambient
      .flatMap(({ movers = [] }) => movers)
      .map(({ path }) => path)
      .filter(({ kind }) => kind === 'swim');

    expect(swims.length).toBeGreaterThan(0);
    for (const { x, y } of swims) {
      const reach = [Math.min(...x) - HALF_FISH, Math.max(...x) + HALF_FISH];
      const bed = ROAD_ROW - Math.max(...columnsOf(...reach).map(riseAt));

      expect(basinAt(reach[0]), `from ${x}`).toBe(basinAt(reach[1]));
      expect(y, `at ${x}`).toBeGreaterThan(ROAD_ROW - fullOf(basinAt(reach[0])));
      expect(y, `at ${x}`).toBeLessThan(bed);
    }
  });
});

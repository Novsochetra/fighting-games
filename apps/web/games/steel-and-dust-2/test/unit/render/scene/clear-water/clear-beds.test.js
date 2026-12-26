import { describe, expect, it } from 'vitest';
import {
  bedAt,
  planOf,
  sillAt,
  stretched,
} from '../../../../../src/render/scene/clear-water/clear-beds.js';
import { BASIN_SPEC, placeOf, standingRoad } from '../../../../support/basin-road.js';
import { rowAt } from '../../../../support/flood-game.js';

// a plan with its places in blocks of the zone, and its rows as rises
function planIn(zone, index) {
  const { mission, floods, terrain } = standingRoad();
  const flood = floods.filter((one) => one.zone === zone)[index];
  const start = placeOf(mission, zone, 0);
  const { stretches, edges } = planOf(flood, { terrain, mission });
  const rise = (row) => (row === null || row === Infinity ? row : 184 - row);

  return {
    stretches: stretches.map(({ from, to, top, foot, bed, stands }) => ({
      ...{ from: (from - start) / 16, to: (to - start) / 16, stands },
      ...{ top: rise(top), foot: rise(foot), bed: rise(bed) },
    })),
    edges: edges.map(({ x, side }) => [(x - start) / 16, side]),
  };
}

describe('the bed under a water', () => {
  const { mission, terrain } = standingRoad();
  const at = (block) => placeOf(mission, 0, block);
  const hollow = { from: at(20), to: at(21), bottom: rowAt(60), floor: rowAt(20) };
  const place = { terrain, hollows: [hollow] };

  it('is the ground, nothing at all in a gap, and none where a wall stands in it', () => {
    expect(bedAt(place, at(12), rowAt(44))).toBe(rowAt(40));
    expect(bedAt(place, at(40), rowAt(-12))).toBe(Infinity);
    expect(bedAt(place, at(21), rowAt(44))).toBeNull();
  });

  it('is the floor of a hollow under the road', () => {
    expect(bedAt(place, at(20), rowAt(40))).toBe(rowAt(20));
    expect(bedAt(place, at(20), rowAt(64))).toBeNull();
  });
});

describe('the face of what stands in a water', () => {
  const under = { from: 0, to: 32, bottom: rowAt(8), floor: rowAt(-12) };

  it('ends where it is hollow under the line, so no light is thrown on the open air there', () => {
    expect(sillAt({ hollows: [under] }, 16, rowAt(20))).toBe(rowAt(8));
  });

  it('goes down to its foot where it is whole, or hollow only over the line', () => {
    expect(sillAt({ hollows: [under] }, 40, rowAt(20))).toBe(Infinity);
    expect(sillAt({ hollows: [under] }, 16, rowAt(0))).toBe(Infinity);
  });
});

describe('a basin’s sheet', () => {
  it('lies from wall to wall, down to its bed and a little over the edge of it', () => {
    expect(planIn(1, 1).stretches).toEqual([
      { from: 33, to: 44, top: 40, foot: 5, bed: 8, stands: false },
    ]);
  });

  it('lies before a pillar that stands in it as deep as beside it', () => {
    const { stretches, edges } = planIn(1, 2);
    expect(stretches.map(({ from, to, stands }) => [from, to, stands])).toEqual([
      [52, 55, false],
      [55, 57, true],
      [57, 60, false],
    ]);
    expect(new Set(stretches.map(({ foot }) => foot))).toEqual(new Set([Infinity]));
    expect(edges).toEqual([
      [52, 1],
      [55, -1],
      [57, 1],
      [60, -1],
    ]);
  });

  it('is none while it is dry', () => {
    expect(planIn(1, 0)).toEqual({ stretches: [], edges: [] });
  });

  it('laps at the wall it ends against, and not where it runs over', () => {
    expect(planIn(0, 1).edges).toEqual([[9, -1]]);
  });
});

describe('the zone’s own water', () => {
  it('lies before the whole road, but under a basin only from its bed down', () => {
    const { stretches } = planIn(0, 0);
    const tops = new Set(stretches.map(({ top }) => top));
    expect(tops).toEqual(new Set([-12]));
    // the last pool goes down under the screen, so nothing of the lake is before it
    const pool = stretches.filter(({ from, to }) => from < 63 && to > 54);
    expect(pool).toEqual([]);
  });

  it('is the only water where a basin is a place further in on it', () => {
    const [weirs, ...others] = BASIN_SPEC.zones;
    const { flood } = weirs;
    const further = flood.basins.map(([from, to, level]) => [from, to, level, { within: true }]);
    const zones = [{ ...weirs, flood: { ...flood, basins: further } }, ...others];
    const { mission, floods, terrain } = standingRoad({ ...BASIN_SPEC, zones });
    const [own] = floods;
    const basins = floods.filter(({ basin, zone }) => basin && zone === 0);
    const place = { terrain, mission };
    const alone = { terrain: { ...terrain, floods: [own] }, mission };

    expect(planOf(own, place).stretches).toEqual(planOf({ ...own }, alone).stretches);
    for (const basin of basins) {
      const feet = planOf(basin, place).stretches.map(({ foot }) => foot);
      expect(new Set(feet)).toEqual(new Set([Math.round(own.level)]));
    }
  });

  it('is looked for once for each level of the waters', () => {
    const { mission, floods, terrain } = standingRoad();
    const place = { terrain, mission };
    const first = planOf(floods[0], place);
    expect(planOf(floods[0], place)).toBe(first);

    floods.find(({ basin }) => basin).level -= 1;
    expect(planOf(floods[0], place)).not.toBe(first);
  });
});

describe('columns side by side', () => {
  it('are one stretch as long as they are the same', () => {
    const [low, high] = [{ foot: 1 }, { foot: 2 }];
    expect(stretched([low, { ...low }, null, low, high], 10)).toEqual([
      { from: 10, to: 12, foot: 1 },
      { from: 13, to: 14, foot: 1 },
      { from: 14, to: 15, foot: 2 },
    ]);
  });
});

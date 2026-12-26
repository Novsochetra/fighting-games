import { describe, expect, it } from 'vitest';
import { floodsGap } from '../../../src/data/missions/basins-layout.js';
import { isDry, withBasins } from '../../../src/data/missions/basins.js';
import { floodAt, levelAt, surfaceAt } from '../../../src/data/missions/floods.js';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { createFloods } from '../../../src/sim/stage/create-floods.js';
import { BASIN_SPEC, placeOf, standingRoad } from '../../support/basin-road.js';
import { FLOOD_SPEC } from '../../support/flood-road.js';

const row = (rise) => 184 - rise;

const zone = (flood, more = {}) => ({
  label: 'Bank',
  screens: 2,
  tiles: 'np-causeway',
  scene: 'causeway',
  ground: [
    [-300, 32],
    [100, 32],
    [100, 0],
    [260, 0],
    [260, 32],
    [768, 32],
  ],
  waves: [{ kinds: ['knife'], at: 180 }],
  flood,
  ...more,
});

const basinsOf = (...zones) =>
  standingRoad({ ...BASIN_SPEC, zones }).floods.filter(({ basin }) => basin);

describe("a zone's basins, laid out", () => {
  it('are waters of their own after the zone’s, each found at its own spots', () => {
    const { mission, floods, terrain } = standingRoad();
    expect(floods.map(({ basin = false }) => basin)).toEqual([
      ...[false, false],
      ...Array(8).fill(true),
    ]);

    const rows = [2, 6, 12, 21, 26, 35, 40, 58].map((block) =>
      surfaceAt(terrain, placeOf(mission, 0, block)),
    );
    expect(rows).toEqual([-12, 20, 44, -12, 52, 28, -12, 32].map(row));
  });

  it('take the look of their zone, but for what they say themselves', () => {
    const { floods } = standingRoad();
    const [, second, third] = floods.filter(({ basin }) => basin);
    expect([second.glints, third.glints]).toEqual(['glints', undefined]);
    expect(floods.filter(({ basin, zone: at }) => basin && at === 1)[0].look).toBe('pools');
  });

  it('are dry at their bed where they are written null, and have a level after every wave', () => {
    const [filling, draining, still] = standingRoad().floods.slice(-3);
    expect(filling.levels).toEqual([0, 36, 36, 36].map(row));
    expect(draining.levels).toEqual([40, 40, 8, 8].map(row));
    expect(still.levels).toEqual([40, 40, 40, 40].map(row));
    expect([filling, draining, still].map(isDry)).toEqual([true, false, false]);
  });

  it('never stand over the ankles on the only floor of a wave still to be fought there', () => {
    const [basin] = basinsOf(zone({ basins: [[100, 260, 24]] }));
    expect(basin.levels).toEqual([row(4), row(24)]);

    const bridge = [{ at: 160, width: 60, top: 32, kind: 'tile' }];
    const [bridged] = basinsOf(zone({ basins: [[100, 260, 24]] }, { platforms: bridge }));
    expect(bridged.levels).toEqual([row(24), row(24)]);
  });

  it('take what floats over them from the zone’s own water', () => {
    const flood = {
      levels: [-12, -12],
      floats: [
        [180, 'raft'],
        [400, 'boat'],
      ],
      basins: [[100, 260, 24]],
    };
    const { floods } = standingRoad({ ...BASIN_SPEC, zones: [zone(flood)] });
    expect(floods.map(({ floats }) => floats.map(({ piece }) => piece))).toEqual([
      ['boat'],
      ['raft'],
    ]);
  });

  it('are a place further in on the zone’s own water where they say so', () => {
    const spots = [
      [100, 160, 24, { within: true }],
      [160, 260, 24],
    ];
    const basins = basinsOf(zone({ levels: [8, 8], basins: spots }));
    expect(basins.map(({ within }) => within)).toEqual([true, false]);
  });

  it('have a bank of their own to climb out on only where they say so', () => {
    const [free, held] = basinsOf(
      zone({
        basins: [
          [100, 160, 24],
          [200, 260, 24, { bank: 'left' }],
        ],
      }),
    );
    expect([free.bank, held.bank]).toEqual([null, 'left']);
  });

  it('leave a road without any as it was', () => {
    const mission = layoutMission(FLOOD_SPEC, 98);
    const floods = createFloods(mission);
    expect(withBasins(mission, floods)).toBe(floods);
  });
});

describe('a gap in a zone with basins', () => {
  it('is full of water where a basin lies over it, or the zone has a water of its own', () => {
    expect(floodsGap({ basins: [[100, 200, 0]] }, [120, 160])).toBe(true);
    expect(floodsGap({ basins: [[100, 200, 0]] }, [240, 260])).toBe(false);
    expect(floodsGap({ levels: [-12] }, [240, 260])).toBe(true);
    expect(floodsGap(undefined, [240, 260])).toBe(false);
  });
});

describe('two zones that meet at a basin', () => {
  const meeting = (level) => {
    const first = zone({ levels: [-12, -12] });
    const second = zone({ levels: [12, 12], basins: [[-148, 90, level, { over: true }]] });
    const { mission, floods } = standingRoad({ ...BASIN_SPEC, zones: [first, second] });

    return { floods, edge: floods[1].from, left: mission.zones[1].left };
  };

  it('stretches the basin to the end of its zone’s water, if it comes near it', () => {
    const { floods, edge, left } = meeting(-12);
    expect(floods[2]).toMatchObject({ from: edge, to: left + 90 });
  });

  it('runs down to the basin’s level, and not to the water behind it', () => {
    const { floods, edge } = meeting(-12);
    expect(levelAt(floods, floods[0], edge - 1)).toBe(row(-12));
    expect(floodAt({ floods }, edge)).toBe(floods[2]);

    const steps = meeting(-20);
    expect(levelAt(steps.floods, steps.floods[0], steps.edge - 1)).toBeGreaterThan(row(-13));
  });
});

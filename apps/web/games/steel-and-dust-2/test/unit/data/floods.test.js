import { describe, expect, it } from 'vitest';
import { FLOOD } from '../../../src/data/flood.js';
import { FALLS } from '../../../src/data/missions/flood-falls.js';
import {
  depthAt,
  floodAt,
  levelAt,
  standingWaves,
  surfaceAt,
  waterBehind,
} from '../../../src/data/missions/floods.js';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createFloods, hasFlood } from '../../../src/sim/stage/create-floods.js';
import { FLOOD_SPEC } from '../../support/flood-road.js';

const row = (rise) => 184 - rise;

const zone = (flood, more = {}) => ({
  label: 'Dike',
  screens: 2,
  tiles: 'bs-moat',
  scene: 'moat',
  ground: [
    [-300, 32],
    [768, 32],
  ],
  waves: [{ kinds: ['knife'], at: 140 }],
  ...(flood && { flood }),
  ...more,
});

const road = (...zones) => layoutMission({ ...FLOOD_SPEC, zones }, 98);
const watersOf = (...zones) => {
  const mission = road(...zones);

  return { mission, floods: createFloods(mission) };
};

describe("a zone's flood, laid out", () => {
  it('turns its rises into rows and its offsets into places on the road', () => {
    const flood = { levels: [-8, 6], past: [[200, 10]], turned: 4, floats: [[90, 'raft']] };
    const [{ flood: laid }] = road(zone(flood)).zones;
    expect(laid).toEqual({
      levels: [192, 178],
      floors: null,
      past: [{ at: 500, row: 174 }],
      turned: 180,
      behind: null,
      floats: [{ x: 390, piece: 'raft', sink: 1, bob: 0 }],
      rushes: [],
    });
  });

  it('keeps what a zone says of a water seen into, as it is', () => {
    const drowned = { things: [[80, 'jar', 216]] };
    const seenInto = { look: 'pools', glints: 'glints', shade: 0.4, still: true, drowned };
    const [{ flood }] = road(zone({ levels: [-8, 6], ...seenInto })).zones;
    expect(flood).toMatchObject(seenInto);
    expect(flood.drowned).toBe(drowned);
  });

  it("shows at the road's back too, where it says how high", () => {
    const { mission, floods } = watersOf(zone({ levels: [-8], behind: 41 }));
    const terrain = { ...mission.terrain, floods };

    expect(waterBehind(terrain, 400)).toBe(row(41));
    expect(surfaceAt(terrain, 700)).toBe(row(-8));
  });

  it('ends at the wall it is told to, and joins nothing beyond it', () => {
    const { mission, floods } = watersOf(
      zone({ levels: [-8], until: 400 }),
      zone({ levels: [40] }, { label: 'Beyond' }),
    );
    const [first] = floods;
    const { left } = mission.zones[0];

    expect(first.to).toBe(left + 400);
    expect(floodAt({ floods }, left + 401)).not.toBe(first);
    expect(surfaceAt({ ...mission.terrain, floods }, left + 399)).toBe(row(-8));
  });

  it('is nothing at all on a road without one', () => {
    for (const mission of MISSIONS.slice(0, 19)) {
      expect(hasFlood(mission), mission.name).toBe(false);
    }

    expect(surfaceAt({}, 100)).toBeNull();
    expect(depthAt({}, 100, 300)).toBe(0);
  });

  it('is the only water of its gaps, whatever look they are given', () => {
    const { water } = road(zone({ levels: [0, 8] }, { moats: [[300, 340, 'pool']] })).terrain;
    expect(water).toEqual([
      expect.objectContaining({ from: 600, to: 640, air: true, pool: false, level: Infinity }),
    ]);
  });
});

describe('how high it may come', () => {
  it("reads a wave's floor from the ground where the wave is called, or takes it as written", () => {
    expect(watersOf(zone({ levels: [-8, 6] })).floods[0].floors).toEqual([row(32)]);
    expect(watersOf(zone({ levels: [-8, 6], floors: [40] })).floods[0].floors).toEqual([row(40)]);
  });

  it('never stands deeper than the ankles over a floor still to be fought on', () => {
    const { floods } = watersOf(zone({ levels: [90, 90] }));
    expect(floods[0].level).toBe(row(32) - FLOOD.ankle);
    expect(floods[0].limits).toEqual([row(32 + FLOOD.ankle), -Infinity]);
  });
});

describe('where two waters meet', () => {
  const pair = (high, low) =>
    watersOf(zone({ levels: [high, high] }), zone({ levels: [low, low] }));

  const rowsRound = (floods) =>
    Array.from({ length: 400 }, (_, i) => surfaceAt({ floods }, floods[0].to - 200 + i));

  const stepsOf = (rows) => rows.slice(1).map((next, i) => next - rows[i]);

  it('slopes from the higher to the lower where there is little between them, half way at their edge', () => {
    const { floods } = pair(6, -4);
    const [high, low] = floods;
    expect(high.to).toBe(low.from);
    expect(levelAt(floods, high, high.to - 0.001)).toBeCloseTo(row(1), 1);

    const rows = rowsRound(floods);
    expect([rows[0], rows[399]]).toEqual([row(6), row(-4)]);
    expect(new Set(stepsOf(rows))).toEqual(new Set([0, 1]));
    expect(standingWaves(floods, high)).toEqual([]);
  });

  it('goes down a long way in three falls, a wave standing at the foot of each', () => {
    const { floods } = pair(20, -12);
    const rows = rowsRound(floods);
    expect([rows[0], rows[399]]).toEqual([row(20), row(-12)]);
    expect(new Set(stepsOf(rows))).toEqual(new Set([-1, 0, 1]));

    const waves = standingWaves(floods, floods[0]);
    expect(waves).toHaveLength(FALLS.count);
    for (const { x, row: crest, rightward } of waves) {
      expect(rightward).toBe(true);
      expect(surfaceAt({ floods }, x)).toBe(crest);
      expect(surfaceAt({ floods }, x - 6)).toBeGreaterThan(crest);
      expect(surfaceAt({ floods }, x + 6)).toBeGreaterThan(crest);
    }
  });

  it('goes down the same way to the left', () => {
    const { floods } = pair(-12, 20);
    const [left, right] = [rowsRound(floods), rowsRound(pair(20, -12).floods)];
    left.slice(1).forEach((found, i) => expect(found).toBe(right[399 - i]));

    const waves = standingWaves(floods, floods[0]);
    expect(waves.map(({ rightward }) => rightward)).toEqual([false, false, false]);
    expect(waves.map(({ x, row: crest }) => surfaceAt({ floods }, x) - crest)).toEqual([0, 0, 0]);
  });

  it('runs down out of sight where the next zone has no water', () => {
    const { floods } = watersOf(zone({ levels: [20, 20] }), zone(null));
    expect(surfaceAt({ floods }, floods[0].to - 0.5)).toBeGreaterThan(216);
    expect(floodAt({ floods }, floods[0].to + 1)).toBeNull();
  });

  it('is cut where a ride parts the zones, as their roads never meet on the screen', () => {
    const exit = { kind: 'lift', at: 600, width: 96, ride: 300, art: 'hoist' };
    const { mission, floods } = watersOf(
      zone({ levels: [20, 20] }, { exit }),
      zone({ levels: [-12, 0] }),
    );
    expect([floods[0].to, floods[1].from]).toEqual([
      mission.zones[0].right,
      mission.zones[0].right,
    ]);
    expect(levelAt(floods, floods[0], floods[0].to - 1)).toBe(row(20));
  });
});

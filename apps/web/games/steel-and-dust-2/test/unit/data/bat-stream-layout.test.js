import { describe, expect, it } from 'vitest';
import { FIRE_KINDS } from '../../../src/data/bat-stream.js';
import { layoutBatStream, layoutFires } from '../../../src/data/missions/bat-stream-layout.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { DEEP_EXIT } from '../../../src/data/missions/specs/26-phnom-banan-exits.js';
import { FIVE_TOWERS } from '../../../src/data/missions/specs/26-phnom-banan-towers.js';
import { layoutTerrain } from '../../../src/data/missions/terrain.js';

const HALF_WIDTHS = { pedestal: 13, altar: 13 };
const zones = [{ left: 100, right: 900 }];
const ground = [
  [0, 0],
  [400, 0],
  [400, 48],
  [800, 48],
];
const placed = (spec) => layoutFires([spec], zones, layoutTerrain([{ ground }], zones, 900));

describe('the bat stream of a zone', () => {
  it('is counted from its left wall', () => {
    const stream = layoutBatStream(
      { first: 60, every: 500, lee: [[10, 40]], calls: [{ at: 30, lasts: 90 }] },
      100,
    );

    expect(stream).toMatchObject({
      first: 60,
      every: 500,
      lee: [[110, 140]],
      calls: [{ at: 130, lasts: 90 }],
      sky: false,
    });
  });

  it('comes only when it is called where it has no rhythm', () => {
    expect(layoutBatStream({}, 0)).toMatchObject({ first: null, every: null, calls: [] });
  });
});

describe('the fires of a zone', () => {
  it('stand on the ground under them, or on what is walked at their rise', () => {
    const fires = placed({ fires: [{ x: 500 }, { x: 100, rise: 32, kind: 'bowl' }] });

    expect(fires.map(({ x, y }) => [x, y])).toEqual([
      [600, 136],
      [200, 152],
    ]);
  });

  it('shelter by their kind, or by their own round', () => {
    const fires = placed({
      fires: [
        { x: 9, kind: 'bowl' },
        { x: 9, round: 52 },
      ],
    });

    expect(fires.map(({ round }) => round)).toEqual([FIRE_KINDS.bowl.round, 52]);
  });

  it('hang over the floor they light, so who walks there stands in their round', () => {
    const [lamp] = placed({ fires: [{ x: 100, kind: 'sconce', up: 40 }] });

    expect(lamp).toMatchObject({ y: 144, floor: 184 });
  });

  it('count the campfires of a zone the bats cross, which draw themselves', () => {
    const fires = placed({ batStream: {}, campfires: [300, [500, 0]] });

    expect(fires).toHaveLength(2);
    expect(fires[0]).toMatchObject({ x: 400, y: 184, kind: 'hearth', unseen: true });
    expect(placed({ campfires: [300] })).toEqual([]);
  });

  it('stand clear of the lift shaft and of each other on the Five Towers', () => {
    const { fires } = FIVE_TOWERS;
    const [from, to] = [DEEP_EXIT.arriveAt, DEEP_EXIT.arriveAt + DEEP_EXIT.width];
    const width = FIVE_TOWERS.ground.at(-1)[0];

    for (const { x, kind } of fires) {
      const halfWidth = HALF_WIDTHS[kind];

      expect(x + halfWidth > from && x - halfWidth < to).toBe(false);
      expect(x + halfWidth).toBeLessThanOrEqual(width);
    }

    fires.slice(1).forEach(({ x }, i) => expect(x - fires[i].x).toBeGreaterThan(60));
  });

  it('are on no road that writes none', () => {
    const others = MISSIONS.filter(({ theme }) => theme !== 'phnomBanan');

    expect(others.flatMap(({ fires }) => fires)).toEqual([]);
    expect(others.flatMap((mission) => mission.zones).some((zone) => zone.batStream)).toBe(false);
  });
});

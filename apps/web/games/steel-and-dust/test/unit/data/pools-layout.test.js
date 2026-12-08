import { describe, expect, it } from 'vitest';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { MOAT_LEVEL, POOL_LEVEL } from '../../../src/data/missions/moats.js';

const mission = layoutMission(
  {
    name: 'Test',
    theme: 'pineRidge',
    crates: ['ration'],
    endWall: 'tpDoorBroken',
    zones: [
      {
        screens: 2,
        ground: [
          [-300, 32],
          [768, 32],
        ],
        moats: [
          [100, 120, 'pool'],
          [200, 220],
        ],
        shallows: [[80, 300]],
        waves: [['knife']],
      },
    ],
  },
  0,
);

describe("a zone's seen water", () => {
  it('carves its pools with their water just under the road, the others under the screen', () => {
    const [pool, moat] = mission.terrain.water;

    expect(pool).toMatchObject({ from: 400, to: 420, pool: true, level: POOL_LEVEL });
    expect(moat).toMatchObject({ from: 500, to: 520, level: MOAT_LEVEL });
    expect(moat.pool).toBeUndefined();
  });

  it('lays its shallows on the road in the world', () => {
    expect(mission.shallows).toEqual([{ from: 380, to: 600 }]);
  });
});

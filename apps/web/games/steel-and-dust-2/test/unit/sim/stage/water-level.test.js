import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { POOL_LEVEL } from '../../../../src/data/missions/moats.js';
import { groundAt } from '../../../../src/sim/stage/terrain.js';
import { waterLevelAt } from '../../../../src/sim/stage/water-level.js';

const sambor = MISSIONS.find(({ theme }) => theme === 'samborPreiKuk');
const { index: missionIndex, shallows, terrain } = sambor;
const game = { missionIndex, terrain };

const wadedColumns = shallows.flatMap(({ from, to }) =>
  Array.from({ length: to - from }, (_, i) => from + i),
);
const poolsOf = (mission) => (mission.terrain.water ?? []).filter((span) => span.pool);
const isUnderwater = (x) => groundAt(terrain, x) > POOL_LEVEL;

describe('the level of the water at a place on the road', () => {
  it("is the pool's own in a gap between its piers", () => {
    const pooled = MISSIONS.find((mission) => poolsOf(mission).length > 0);
    const [pool] = poolsOf(pooled);

    expect(waterLevelAt({ missionIndex: pooled.index, terrain: pooled.terrain }, pool.from)).toBe(
      POOL_LEVEL,
    );
  });

  it('is the same over a bed that is waded in', () => {
    const waded = wadedColumns.filter(isUnderwater);

    expect(waded.length).toBeGreaterThan(0);
    expect(waded.every((x) => waterLevelAt(game, x) === POOL_LEVEL)).toBe(true);
  });

  it('is none where the road stands out of the shallows', () => {
    const dry = wadedColumns.filter((x) => !isUnderwater(x));

    expect(dry.length).toBeGreaterThan(0);
    expect(dry.every((x) => waterLevelAt(game, x) === null)).toBe(true);
  });

  it('is none on a road without water', () => {
    expect(waterLevelAt({ missionIndex: 0, terrain: MISSIONS[0].terrain }, 100)).toBe(null);
  });
});

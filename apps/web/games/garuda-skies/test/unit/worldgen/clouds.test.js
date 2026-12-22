import { beforeAll, describe, expect, it, vi } from 'vitest';
import { PUFF_GRID } from '../../../src/config.js';
import { clouds } from '../../../src/worldgen/clouds.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

const recipe = {
  clouds: { chance: 0.42, narrow: 90, wide: 190, crowding: 200 },
  sun: { x: 0.6, y: 0.5, z: 0.6 },
};

describe('the clouds over a world', () => {
  let sky;

  beforeAll(() => {
    sky = clouds({ recipe });
  });

  it('stands some clouds and leaves some sky between them, none below the sea', () => {
    const covered = sky.tops.filter((top) => top > 1).length / sky.tops.length;

    expect(covered).toBeGreaterThan(0.05);
    expect(covered).toBeLessThan(0.9);
    expect(sky.tops.every((top) => top >= 0 && top < 1000)).toBe(true);
  });

  it('hands on the height of each cell beside a light between nothing and full', () => {
    const [finest] = sky.surface;
    const isKept = sky.tops.every((top, i) => finest[i * 2] === top);
    const isLit = finest.every((value, i) => i % 2 === 0 || (value >= 0 && value <= 1));

    expect(finest).toHaveLength(PUFF_GRID * PUFF_GRID * 2);
    expect(isKept).toBe(true);
    expect(isLit).toBe(true);
  });

  it('gives a ray levels that rise to the highest cloud', () => {
    const highest = sky.tops.reduce((most, top) => Math.max(most, top), 0);

    expect(sky.peaks).toHaveLength(Math.log2(PUFF_GRID) + 1);
    expect(sky.peaks.at(-1)[0]).toBe(highest);
  });

  it('carries a cloud that hangs over one edge on at the other', () => {
    const at = (x, y) => sky.tops[y * PUFF_GRID + x];
    const rows = Array.from({ length: PUFF_GRID }, (_, y) => y);
    const over = rows.filter((y) => at(0, y) > 1 && at(PUFF_GRID - 1, y) > 1);
    const within = sky.tops.reduce((most, top, i) => {
      const isRowEnd = i % PUFF_GRID === PUFF_GRID - 1;

      return isRowEnd ? most : Math.max(most, Math.abs(top - sky.tops[i + 1]));
    }, 0);
    const across = rows.map((y) => Math.abs(at(0, y) - at(PUFF_GRID - 1, y)));

    expect(over.length).toBeGreaterThan(20);
    expect(Math.max(...across)).toBeLessThanOrEqual(within);
  });
});

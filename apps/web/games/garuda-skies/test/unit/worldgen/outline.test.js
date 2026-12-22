import { describe, expect, it } from 'vitest';
import { COARSE_GRID } from '../../../src/config.js';
import { outline } from '../../../src/worldgen/outline.js';

const recipe = { outline: (mapX, mapY) => mapX * COARSE_GRID + mapY * COARSE_GRID * 1000 };

describe('the rough shape of the land', () => {
  it('asks the world for each cell of a strip by its place on the map', () => {
    const { land } = outline({ recipe, from: 10, upto: 12 });

    expect(land).toHaveLength(2 * COARSE_GRID);
    expect(land[0]).toBe(10_000);
    expect(land[COARSE_GRID - 1]).toBe(10_000 + COARSE_GRID - 1);
    expect(land[COARSE_GRID + 3]).toBe(11_003);
  });
});

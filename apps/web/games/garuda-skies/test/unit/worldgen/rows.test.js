import { describe, expect, it } from 'vitest';
import { COARSE_GRID, GRID } from '../../../src/config.js';
import { coarseIndex, gridReader, rowReader } from '../../../src/worldgen/rows.js';

describe('the rows the land is kept in', () => {
  it('wraps a place on the coarse grid round both edges', () => {
    expect(coarseIndex(3, 2)).toBe(2 * COARSE_GRID + 3);
    expect(coarseIndex(3 + COARSE_GRID, 2 - COARSE_GRID)).toBe(coarseIndex(3, 2));
    expect(coarseIndex(-1, -1)).toBe(COARSE_GRID * COARSE_GRID - 1);
  });

  it('reads a strip by the map’s own rows, margin and all', () => {
    const strip = new Float32Array(6 * GRID);
    strip[0] = 1;
    strip[2 * GRID + 5] = 2;
    const read = rowReader(strip, 100, 2);

    expect(read(0, 98)).toBe(1);
    expect(read(5, 100)).toBe(2);
    expect(read(5 - GRID, 100)).toBe(2);
    expect(read(5 + GRID, 100)).toBe(2);
  });

  it('reads the whole map round both edges', () => {
    const rows = new Uint8Array(GRID * GRID);
    rows[GRID * GRID - 1] = 7;
    const read = gridReader(rows);

    expect(read(-1, -1)).toBe(7);
    expect(read(GRID - 1, GRID * 2 - 1)).toBe(7);
  });
});

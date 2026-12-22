import { describe, expect, it, vi } from 'vitest';
import { GRID } from '../../../src/config.js';
import { runStrips, sliceAll, sliceRows, stripsOf } from '../../../src/worldgen/strips.js';

const numberedRows = () => {
  const rows = new Uint16Array(GRID * GRID);
  for (let y = 0; y < GRID; y++) {
    rows.fill(y, y * GRID, (y + 1) * GRID);
  }

  return rows;
};

const rowsOf = (part) => Array.from({ length: part.length / GRID }, (_, i) => part[i * GRID]);

describe('the strips the workers share the map by', () => {
  it.each([
    [2048, 7],
    [512, 3],
    [5, 2],
  ])('cover %i rows with %i strips, none left out and none twice', (size, count) => {
    const strips = stripsOf(size, count);
    const heights = strips.map(({ from, upto }) => upto - from);

    expect(strips).toHaveLength(count);
    expect(strips[0].from).toBe(0);
    expect(strips.at(-1).upto).toBe(size);
    expect(strips.slice(1).map(({ from }) => from)).toEqual(
      strips.slice(0, -1).map(({ upto }) => upto),
    );
    expect(Math.max(...heights) - Math.min(...heights)).toBeLessThanOrEqual(1);
  });

  it('are cut with a margin that comes round from the far edge of the map', () => {
    const rows = numberedRows();

    expect(rowsOf(sliceRows(rows, { from: 0, upto: 2 }, 2))).toEqual([2046, 2047, 0, 1, 2, 3]);
    expect(rowsOf(sliceRows(rows, { from: 2046, upto: 2048 }, 1))).toEqual([2045, 2046, 2047, 0]);
    expect(sliceRows(rows, { from: 0, upto: 2 }, 2)).toBeInstanceOf(Uint16Array);
  });

  it('are cut from every sheet at once, under the same names', () => {
    const rows = numberedRows();
    const cut = sliceAll({ ground: rows, shoreline: rows }, { from: 5, upto: 7 }, 0);

    expect(Object.keys(cut)).toEqual(['ground', 'shoreline']);
    expect(rowsOf(cut.shoreline)).toEqual([5, 6]);
  });

  it('are joined back in order, though the last may be done first', async () => {
    const pool = {
      size: 3,
      run: vi.fn(async (_name, { from, upto, extra }) => {
        await new Promise((resolve) => setTimeout(resolve, 3 - from / 3));
        const row = Float32Array.from({ length: upto - from }, (_, i) => from + i + extra);

        return { row, twice: row.map((value) => value * 2) };
      }),
    };
    const { row, twice } = await runStrips(pool, 'relief', 9, () => ({ extra: 100 }));

    expect(pool.run).toHaveBeenCalledTimes(3);
    expect(row).toEqual(Float32Array.from({ length: 9 }, (_, i) => i + 100));
    expect(twice).toEqual(row.map((value) => value * 2));
  });
});

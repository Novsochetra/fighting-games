import { describe, expect, it } from 'vitest';
import { cellsAlong, cellsBetween, floodCells, paintCells } from '../../../src/edit/tile-edits.js';
import { tileMap } from '../../support/tile-map.js';

const groundOf = (map) => map.layers[0];

describe('painting tiles', () => {
  it('paints cells into a new map, and gives the same map back when nothing changes', () => {
    const map = tileMap();
    const painted = paintCells(map, 'ground', { cells: [{ column: 2, row: 1 }], tile: 2 });

    expect(groundOf(painted).data[8]).toBe(2);
    expect(groundOf(map).data[8]).toBe(0);
    expect(paintCells(map, 'ground', { cells: [{ column: 0, row: 3 }], tile: 1 })).toBe(map);
  });

  it('lists the cells of a box drawn either way', () => {
    expect(cellsBetween({ column: 2, row: 1 }, { column: 1, row: 0 })).toEqual([
      { column: 1, row: 0 },
      { column: 2, row: 0 },
      { column: 1, row: 1 },
      { column: 2, row: 1 },
    ]);
  });

  it('fills every cell joined to the start that holds its tile', () => {
    const sky = floodCells(groundOf(tileMap()), { column: 0, row: 0 });
    const grass = floodCells(groundOf(tileMap()), { column: 5, row: 3 });

    expect(sky).toHaveLength(12);
    expect(grass).toHaveLength(12);
    expect(grass.every(({ row }) => row >= 2)).toBe(true);
  });

  it('fills in the cells a quick stroke skipped', () => {
    expect(cellsAlong({ column: 0, row: 0 }, { column: 3, row: 1 })).toEqual([
      { column: 0, row: 0 },
      { column: 1, row: 0 },
      { column: 2, row: 1 },
      { column: 3, row: 1 },
    ]);
  });
});

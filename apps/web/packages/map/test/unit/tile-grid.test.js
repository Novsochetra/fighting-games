import { describe, expect, it } from 'vitest';
import { EDGE, cellOf, edgeMask, tileAt } from '../../src/tile-grid.js';

const LAYER = {
  tileSize: 16,
  columns: 4,
  rows: 3,
  data: [0, 1, 1, 0, 0, 1, 1, 0, 2, 2, 2, 2],
};

describe('a grid of tiles', () => {
  it('reads a tile by its column and row, and nothing outside the grid', () => {
    expect(tileAt(LAYER, 1, 0)).toBe(1);
    expect(tileAt(LAYER, 0, 2)).toBe(2);
    expect(tileAt(LAYER, 4, 0)).toBeNull();
    expect(tileAt(LAYER, 0, -1)).toBeNull();
  });

  it('finds the sides where a tile meets one of its own kind or the border', () => {
    expect(edgeMask(LAYER, 1, 0)).toBe(EDGE.up | EDGE.right | EDGE.down);
    expect(edgeMask(LAYER, 2, 1)).toBe(EDGE.up | EDGE.left);
    expect(edgeMask(LAYER, 0, 2)).toBe(EDGE.right | EDGE.down | EDGE.left);
  });

  it('finds the cell under a spot of the world', () => {
    expect(cellOf(LAYER, [17, 40])).toEqual({ column: 1, row: 2 });
    expect(cellOf(LAYER, [70, 4])).toBeNull();
  });
});

import { describe, expect, it } from 'vitest';
import { pairedCell } from '../../../../src/render/tiles/tile-cells.js';

describe('a kit painted in pieces two cells wide', () => {
  it('lays each pair left then right, never the same cell twice running', () => {
    const cells = Array.from({ length: 64 }, (_, column) => pairedCell('fill1', column, 48));

    cells.forEach((cell, column) => expect(cell % 2).toBe(column % 2));
    cells.slice(1).forEach((cell, i) => expect(cell).not.toBe(cells[i]));

    // within a run of eight pairs the same pair never stands twice side by side
    for (let i = 0; i + 2 < 16; i += 2) {
      expect(cells[i]).not.toBe(cells[i + 2]);
    }
  });
});

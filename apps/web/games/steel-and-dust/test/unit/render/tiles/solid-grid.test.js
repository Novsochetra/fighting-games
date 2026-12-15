import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { depthsDown, openSides, solidGrid } from '../../../../src/render/tiles/solid-grid.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const ROW = GROUND_Y / 8;

describe('the solid cells of a stretch', () => {
  // a rise 8 high from x 64 to 96, and a block from x 128 to 160 between y 96 and 112
  const terrain = buildTerrain({
    ground: [
      [64, 0],
      [64, 8],
      [96, 8],
      [96, 0],
    ],
  });
  const solid = solidGrid(terrain, [{ from: 128, to: 160, top: 96, bottom: 112 }]);

  it('is solid under the height table to the cell, a half block rise included', () => {
    expect(solid(4, ROW - 1)).toBe(false);
    expect(solid(4, ROW)).toBe(true);
    expect(solid(8, ROW - 1)).toBe(true);
    expect(solid(8, ROW - 2)).toBe(false);
    expect(solid(12, ROW - 1)).toBe(false);
  });

  it('is solid inside a block standing free of the ground, and open round it', () => {
    expect(solid(16, 12)).toBe(true);
    expect(solid(19, 13)).toBe(true);
    expect(solid(20, 12)).toBe(false);
    expect(solid(16, 14)).toBe(false);
  });

  it('counts the solid cells over each one down a column', () => {
    const depths = depthsDown(solid, { column: 16, rows: 15 });

    expect(depths.slice(11, 15)).toEqual([-1, 0, 1, -1]);
  });

  it('finds the sides of a cell that meet open air', () => {
    expect(openSides(solid, { column: 16, row: 12 })).toEqual({
      top: true,
      bottom: false,
      left: true,
      right: false,
    });
    expect(openSides(solid, { column: 8, row: ROW - 1 })).toEqual({
      top: true,
      bottom: false,
      left: true,
      right: false,
    });
  });
});

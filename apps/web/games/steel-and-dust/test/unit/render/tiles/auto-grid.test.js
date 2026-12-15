import { describe, expect, it } from 'vitest';
import { tileAt } from '../../../../../../packages/map/src/tile-grid.js';
import { GROUND_Y } from '../../../../src/config.js';
import { autoLayer } from '../../../../src/render/tiles/auto-grid.js';
import { buildTerrain } from '../../../support/terrain-game.js';

// a bank 32 high between x 64 and 128, a tread 8 high from 160 to 176
const terrain = buildTerrain({
  ground: [
    [64, 0],
    [64, 32],
    [128, 32],
    [128, 0],
    [160, 0],
    [160, 8],
    [176, 8],
    [176, 0],
  ],
});

const row = (y) => y / 8;
const groundRow = row(GROUND_Y);

describe('the grid of an autotiled stretch', () => {
  const layer = autoLayer(terrain, { fromColumn: 2, toColumn: 12, height: 216 });
  const at = (column, y) => tileAt(layer, column - layer.first, row(y));

  it('has a row every half block, and a column more on either side of the stretch', () => {
    expect(layer.rows).toBe(27);
    expect(layer.first).toBe(1);
    expect(layer.columns).toBe(12);
  });

  it('fills each column from its own ground down to the bottom', () => {
    expect([at(3, GROUND_Y - 8), at(3, GROUND_Y), at(3, 208)]).toEqual([0, 1, 1]);
    expect([at(4, GROUND_Y - 40), at(4, GROUND_Y - 32)]).toEqual([0, 1]);
    expect([at(10, GROUND_Y - 16), at(10, GROUND_Y - 8)]).toEqual([0, 1]);
    expect(layer.data.slice(groundRow * 12, groundRow * 12 + 12)).toEqual(Array(12).fill(1));
  });

  it('lays a block free of the ground over the columns it covers, and another material apart', () => {
    const mass = { from: 200, to: 232, top: 96, bottom: 112 };
    const brick = { from: 64, to: 128, kit: 'brick' };

    const laid = autoLayer(terrain, {
      fromColumn: 2,
      toColumn: 16,
      height: 216,
      masses: [mass],
      materials: [brick],
    });
    const tile = (column, y) => tileAt(laid, column - laid.first, row(y));

    expect([12, 13, 14].map((column) => tile(column, 96))).toEqual([1, 1, 1]);
    expect([tile(12, 88), tile(12, 112), tile(15, 96)]).toEqual([0, 0, 0]);
    expect([tile(3, GROUND_Y), tile(4, GROUND_Y - 32), tile(7, GROUND_Y)]).toEqual([1, 2, 2]);
  });
});

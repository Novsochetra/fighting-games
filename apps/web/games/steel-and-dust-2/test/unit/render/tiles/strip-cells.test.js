import { describe, expect, it } from 'vitest';
import { EDGE } from '../../../../../../packages/map/src/tile-grid.js';
import {
  insetBox,
  layWorldTile,
  stripCellOf,
  wrap,
} from '../../../../src/render/tiles/strip-cells.js';
import { drawnBy } from '../../../support/strip-kit.js';

const ALL = EDGE.up | EDGE.right | EDGE.down | EDGE.left;

describe('the cells of a strip kit', () => {
  it('run on along a top and down a side, before the road’s start too', () => {
    const tops = [-1, 0, 1, 4].map((column) => stripCellOf('t', { column, top: 0 }).sx);
    const sides = [0, 2, 4].map((top) => stripCellOf('l', { column: 7, top }).sx);

    expect(tops).toEqual([64, 16, 32, 16]);
    expect(sides).toEqual([0, 16, 0]);
    expect(wrap(-3, 16)).toBe(13);
  });

  it('hold their material clear of an open side’s ragged edge, and whole where they meet', () => {
    expect(insetBox(ALL)).toEqual({ left: 0, top: 0, width: 16, height: 16 });
    expect(insetBox(EDGE.right | EDGE.down)).toEqual({ left: 4, top: 2, width: 12, height: 14 });
    expect(insetBox(EDGE.up | EDGE.left, 8)).toEqual({ left: 0, top: 0, width: 12, height: 4 });
  });

  it('lay one tile in the world’s own rows and columns, in parts where it ends', () => {
    const tile = { image: { recordingId: () => 'tile' }, width: 32, height: 24 };
    const { draws } = drawnBy((context) =>
      layWorldTile(context, tile, { x: 24, y: 40, width: 16, height: 16 }),
    );

    expect(draws).toEqual([
      ['tile', 24, 16, 8, 8, 24, 40],
      ['tile', 0, 16, 8, 8, 32, 40],
      ['tile', 24, 0, 8, 8, 24, 48],
      ['tile', 0, 0, 8, 8, 32, 48],
    ]);
  });
});

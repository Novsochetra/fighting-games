import { describe, expect, it } from 'vitest';
import { EDGE } from '../../../../../../packages/map/src/tile-grid.js';
import { GROUND_Y } from '../../../../src/config.js';
import {
  cellAt,
  closedSides,
  drawLips,
  drawRims,
  drawStripCell,
  fillBoxOf,
} from '../../../../src/render/tiles/strip-rims.js';
import { drawnBy, gridOf, stripLook, stripTops } from '../../../support/strip-kit.js';
import { buildTerrain } from '../../../support/terrain-game.js';

// a post one block wide and 64 high at x 96, a tread half a block thick free in the air at x 160
const terrain = buildTerrain({
  ground: [
    [96, 0],
    [96, 64],
    [112, 64],
    [112, 0],
  ],
});
const tread = { from: 160, to: 192, top: 80, bottom: 88 };
const layer = gridOf(terrain, { masses: [tread] });
const cell = (x, y) => cellAt(layer, x / 16 - layer.first, y / 8);
const top = GROUND_Y - 64;

describe('the rims of a strip kit', () => {
  it('open a half row only on the sides it has itself', () => {
    const upper = cell(96, top);
    const lower = cell(96, top + 8);

    expect(closedSides(upper.pieces) & EDGE.up).toBe(0);
    expect(closedSides(lower.pieces) & EDGE.up).toBe(EDGE.up);
    expect(fillBoxOf(upper)).toEqual({ x: 100, y: top + 2, width: 8, height: 6 });
    expect(fillBoxOf(lower)).toEqual({ x: 100, y: top + 8, width: 8, height: 8 });
  });

  it('open a free tread half a block thick above and below', () => {
    expect(closedSides(cell(160, 80).pieces)).toBe(EDGE.right);
    expect(fillBoxOf(cell(160, 80))).toEqual({ x: 164, y: 82, width: 12, height: 2 });
  });

  it('build a post of its left and right sides, never of one stone on its like', () => {
    const { draws } = drawnBy((context) => drawRims(context, stripLook(), cell(96, top + 24)));

    expect(draws.map(([, sx, sy]) => [sx, sy])).toEqual([
      [0, 40],
      [120, 40],
    ]);
  });

  it('lie over the material, and lips stand in the cell over a top', () => {
    const drawn = drawnBy((context) => {
      drawStripCell(context, stripLook(), cell(96, top));
      drawLips(context, [{ cell: cell(96, top), look: stripLook(), piece: 'lipOne' }]);
    }).draws;

    expect(drawn.map(([name]) => name)).toEqual(['kit-fill', 'kit', 'kit', 'kit']);
    expect(drawn.at(-1)).toEqual(['kit', 96, 0, 16, 16, 96, top - 16]);
  });

  it('lay a run of turf from the long picture by the world’s columns, its ends from the atlas', () => {
    const look = stripLook('kit', { tops: stripTops('turf', 96) });
    const turf = drawnBy((context) => {
      drawRims(context, look, cell(208, GROUND_Y));
      drawLips(context, [{ cell: cell(208, GROUND_Y), look, piece: 'lip' }]);
    }).draws;

    expect(turf).toEqual([
      ['turf', 16, 16, 8, 8, 208, GROUND_Y],
      ['turf', 24, 16, 8, 8, 216, GROUND_Y],
      ['turf', 16, 0, 16, 16, 208, GROUND_Y - 16],
    ]);

    const post = drawnBy((context) => drawRims(context, look, cell(96, top))).draws;

    expect(post.map(([name]) => name)).toEqual(['kit', 'kit']);
  });
});

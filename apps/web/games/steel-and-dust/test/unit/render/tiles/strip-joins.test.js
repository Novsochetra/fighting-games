import { describe, expect, it } from 'vitest';
import { drawJoins } from '../../../../src/render/tiles/strip-joins.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnBy, gridOf, stripLook } from '../../../support/strip-kit.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const terrain = buildTerrain({
  ground: [
    [0, 0],
    [160, 0],
    [160, 48],
    [600, 48],
  ],
});
const materials = [{ from: 160, to: 900, kit: 'other' }];
const looks = [null, stripLook(), stripLook('other')];
const layer = gridOf(terrain, { materials });

function stonesOf() {
  const { context, log } = createRecordingContext(null);
  drawJoins(context, { layer, looks });

  return log
    .filter((call) => call.startsWith('rect('))
    .map((call) => call.slice(5, -1).split(',').map(Number));
}

describe('two materials of strip kits', () => {
  it('reach into each other in stones a few rows tall, to either side of the line', () => {
    const stones = stonesOf();
    const reaches = stones.map(([x, , width]) => (x < 160 ? -width : width));

    expect(stones.every(([x, , width]) => x + width === 160 || x === 160)).toBe(true);
    expect(Math.min(...reaches)).toBeLessThan(-2);
    expect(Math.max(...reaches)).toBeGreaterThan(2);
    expect(Math.max(...reaches.map(Math.abs))).toBeLessThanOrEqual(6);
  });

  it('meet only where both of them are laid', () => {
    expect(Math.min(...stonesOf().map(([, y]) => y))).toBeGreaterThanOrEqual(184);
  });

  it('are laid by each in the other’s column, and not at all where the material goes on', () => {
    const { draws } = drawnBy((context) => drawJoins(context, { layer, looks }));
    const columns = (name) =>
      new Set(draws.filter((draw) => draw[0] === name).map(([, , , , , x]) => x));

    expect(columns('kit-fill')).toEqual(new Set([160]));
    expect(columns('other-fill')).toEqual(new Set([144]));
    expect(
      drawnBy((context) => drawJoins(context, { layer, looks: [null, looks[1], looks[1]] })).log,
    ).toEqual([]);
  });
});

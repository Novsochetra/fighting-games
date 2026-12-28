import { describe, expect, it } from 'vitest';
import { flowsOf } from '../../../../src/render/tiles/strip-flow.js';
import { layStripMass } from '../../../../src/render/tiles/strip-ground.js';
import { drawnBy, gridOf, stripLook } from '../../../support/strip-kit.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const terrain = buildTerrain({ ground: [[0, 0]] });
const FRINGE = 24;
const ROOT = 5;
const ends = { image: { recordingId: () => 'kit-ends' }, width: 64, height: FRINGE * 4 };

// the columns of the strip under the masses, by x, of the strip itself or of its ends
function hung(masses, picture = 'kit-fringe') {
  const looks = [null, stripLook('kit', { ends })];
  const { draws } = drawnBy((context) =>
    layStripMass(context, { layer: gridOf(terrain, { masses }), looks }),
  );

  return new Map(
    draws
      .filter(([name]) => name === picture)
      .map(([, sx, sy, , rows, x, y]) => [x, { sx, sy, rows, y }]),
  );
}

const step = (from, bottom) => ({ from, to: from + 32, top: 32, bottom });
const rowsOf = (columns, from, to) =>
  Array.from({ length: to - from }, (_, i) => columns.get(from + i)?.y).filter(
    (y) => y !== undefined,
  );

describe('a strip that hangs along an arch in one flow', () => {
  it('eases from a step to the next, never a row at once', () => {
    const columns = hung([step(64, 64), step(96, 56), step(128, 48), step(160, 56)]);
    const rows = rowsOf(columns, 80, 176);
    const jumps = rows.slice(1).map((y, i) => Math.abs(y - rows[i]));

    expect(rows.length).toBe(96);
    expect(rows[0]).toBe(64 - ROOT);
    expect(Math.min(...rows)).toBe(48 - ROOT);
    expect(Math.max(...jumps)).toBe(1);
  });

  it('fills what the curve leaves open under a higher step with the kit’s own stone', () => {
    const columns = hung([step(64, 64), step(96, 48)], 'kit-ends');
    const spandrel = [...columns.entries()].filter(([, { sy }]) => sy === FRINGE * 3);

    expect(spandrel.length).toBeGreaterThan(0);
    expect(spandrel.every(([x, { y }]) => x >= 96 && y === 48 - ROOT)).toBe(true);
  });

  it('takes a run’s open ends, and a block on its own, from the pictures painted for them', () => {
    const run = hung([{ from: 64, to: 160, top: 40, bottom: 56 }], 'kit-ends');
    const lone = hung([{ from: 64, to: 80, top: 40, bottom: 56 }], 'kit-ends');

    expect(run.get(70)).toMatchObject({ sx: 6, sy: 0, rows: FRINGE });
    expect(run.get(150)).toMatchObject({ sx: 22, sy: FRINGE });
    expect(run.has(100)).toBe(false);
    expect(lone.get(70)).toMatchObject({ sx: 6, sy: FRINGE * 2 });
  });
});

it('undersides far over one another, or of two kits, are flows of their own', () => {
  const [look, other] = [{}, {}];
  const place = (index, row, kit = look) => ({ index, row, look: kit });
  const flows = flowsOf([place(2, 9), place(0, 4), place(1, 5), place(3, 9, other)]);

  expect(flows.map((flow) => flow.map(({ index }) => index))).toEqual([[0, 1], [2], [3]]);
});

import { describe, expect, it } from 'vitest';
import { layStripMass } from '../../../../src/render/tiles/strip-ground.js';
import { drawnBy, gridOf, stripLook } from '../../../support/strip-kit.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const terrain = buildTerrain({ ground: [[0, 0]] });
const FRINGE = 24;
const ROOT = 5;

// the strip's columns under the masses, by x: [source x, source row, rows, y] of each
function hung(masses, { looks = [null, stripLook()], materials } = {}) {
  const { draws } = drawnBy((context) =>
    layStripMass(context, { layer: gridOf(terrain, { masses, materials }), looks }),
  );

  return new Map(
    draws
      .filter(([name]) => name.endsWith('fringe'))
      .map(([, sx, sy, , rows, x, y]) => [x, { sx, sy, rows, y }]),
  );
}

const shelf = { from: 64, to: 160, top: 40, bottom: 56 };

describe('what hangs under a strip kit’s undersides', () => {
  it('is one strip in the world’s own columns, its root up in the rim', () => {
    const columns = hung([shelf]);

    expect(columns.get(100)).toEqual({ sx: 36, sy: 0, rows: FRINGE, y: 56 - ROOT });
    expect(columns.get(130).sx).toBe(2);
  });

  it('grows from nothing at an open end', () => {
    const columns = hung([shelf]);
    const rows = [64, 65, 66, 67, 70].map((x) => columns.get(x)?.rows ?? 0);

    expect(rows).toEqual([0, 0, 11, 13, 19]);
    expect(columns.get(157).rows).toBe(11);
    expect(columns.has(158)).toBe(false);
  });

  it('starts at the foot of the stone a step closes it with, and whole beside a post', () => {
    const stepped = [shelf, { from: 160, to: 256, top: 40, bottom: 64 }];
    const post = { from: 256, to: 272, top: 40, bottom: 184 };
    const columns = hung([...stepped, post]);

    expect(columns.get(159).rows).toBe(15);
    expect(columns.get(255).rows).toBe(FRINGE);
  });

  it('hangs on over the hollows of a wall beside it, where the kit says how deep they are', () => {
    const post = { from: 160, to: 176, top: 40, bottom: 184 };
    const hollow = stripLook('kit', { shading: { ...stripLook().shading, hollow: 3 } });

    expect(hung([shelf, post]).has(160)).toBe(false);
    expect(
      [...hung([shelf, post], { looks: [null, hollow] }).keys()].filter((x) => x > 159),
    ).toEqual(expect.arrayContaining([160, 161, 162]));
    expect(hung([shelf], { looks: [null, hollow] }).has(160)).toBe(false);
  });

  it('keeps its tips and stays clear of a head where a floor lies near', () => {
    const low = { from: 64, to: 160, top: 120, bottom: 136 };

    expect(hung([low]).get(100)).toEqual({ sx: 36, sy: 11, rows: 13, y: 136 - ROOT });
  });

  it('ends where the material does, and is not there for a kit without one', () => {
    const looks = [null, stripLook(), stripLook('other')];
    const joined = hung([shelf], { looks, materials: [{ from: 112, to: 500, kit: 'other' }] });

    expect([joined.get(111).rows, joined.get(112).rows]).toEqual([7, 7]);
    expect(hung([shelf], { looks: [null, stripLook('kit', { fringe: null })] }).size).toBe(0);
  });
});

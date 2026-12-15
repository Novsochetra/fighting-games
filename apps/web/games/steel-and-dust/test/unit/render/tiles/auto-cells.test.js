import { describe, expect, it } from 'vitest';
import {
  AUTO_CELLS,
  autoCellOf,
  edgeOf,
  fillOf,
  olderLayout,
} from '../../../../src/render/tiles/auto-cells.js';
import { cellOf } from '../../../../src/render/tiles/tile-cells.js';

function copies(atlas) {
  const drawn = new Map();
  const canvas = {
    getContext: () => ({
      drawImage: (...[, sx, sy, , , x, y]) => drawn.set(`${x},${y}`, `${sx},${sy}`),
    }),
  };

  olderLayout(() => canvas, atlas);

  return drawn;
}

describe('an autotile kit', () => {
  it('lays its pieces eight to a row, on 16 x 16 cells, none over another', () => {
    const taken = Object.values(AUTO_CELLS).flatMap(([row, first, count]) =>
      Array.from({ length: count }, (_, i) => `${first + i},${row}`),
    );

    expect(new Set(taken).size).toBe(taken.length);
    expect(
      Object.values(AUTO_CELLS).every(([row, first, count]) => row < 11 && first + count <= 8),
    ).toBe(true);
  });

  it('picks a variant of a piece by its seed', () => {
    expect([0, 1, 5].map((seed) => autoCellOf('t', seed))).toEqual([
      { sx: 16, sy: 16 },
      { sx: 32, sy: 16 },
      { sx: 32, sy: 16 },
    ]);
    expect(autoCellOf('innerBR', 7)).toEqual({ sx: 80, sy: 32 });
  });

  it('lays one fill in six from its odd stones, if it has them', () => {
    expect([0, 1, 5, 6].map((seed) => fillOf('c', seed, true))).toEqual(['c2', 'c', 'c', 'c2']);
    expect(fillOf('c', 3, false)).toBe('c');
    expect(fillOf('t', 3, true)).toBe('t');
    expect(autoCellOf('c2', 5)).toEqual({ sx: 80, sy: 128 });
  });

  it("is laid out again as an older kit, so a ride's courses and caps are the same stone", () => {
    const drawn = copies({ width: 128, height: 128 });

    const older = (piece, seed = 0) => {
      const { sx, sy } = cellOf(piece, seed);

      return drawn.get(`${sx},${sy}`);
    };

    const auto = (piece, seed = 0) => {
      const { sx, sy } = autoCellOf(piece, seed);

      return `${sx},${sy}`;
    };

    expect(older('capL')).toBe(auto('tl'));
    expect(older('faceR', 1)).toBe(auto('r', 1));
    expect(older('under', 3)).toBe(auto('b', 3));
    expect(older('ledgeM')).toBe(auto('capM'));
    expect(older('back', 5)).toBe(auto('c', 5));
    expect(older('deep', 2)).toBe(auto('c', 2));
  });

  it('lays risers and treads from its full pieces until the kit has its edge rows', () => {
    const pieces = ['riserL', 'riserR', 'halfL', 'halfM', 'halfR', 'halfOne', 'c'];

    expect(pieces.map((piece) => edgeOf(piece, false))).toEqual([
      'tl',
      'tr',
      'capL',
      'capM',
      'capR',
      'single',
      'c',
    ]);
    expect(edgeOf('riserL', true)).toBe('riserL');
    expect(autoCellOf('riserR', 1)).toEqual({ sx: 48, sy: 160 });
  });
});

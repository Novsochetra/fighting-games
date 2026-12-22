import { describe, expect, it } from 'vitest';
import { GRID } from '../../../src/config.js';
import { paint } from '../../../src/worldgen/paint.js';

const ROWS = 2;
const MARGIN = 1;

const world = {
  sun: { x: 0, y: 0.5, z: 0 },
  terraces: 0.25,
  land: () => [200, 100, 40],
  floating: ({ shore }) => (shore < -100 ? [250, 250, 250] : undefined),
};

function paintedCells(cells) {
  const length = GRID * ROWS;
  const tall = GRID * (ROWS + MARGIN * 2);
  const job = {
    recipe: world,
    surface: new Float32Array(tall),
    ground: new Float32Array(tall).fill(5),
    shoreline: new Float32Array(length).fill(10),
    crown: new Float32Array(length),
    kinds: new Uint8Array(length),
    sunlit: new Uint8Array(length).fill(200),
    open: new Uint8Array(length).fill(255),
    from: 40,
    upto: 40 + ROWS,
    margin: MARGIN,
  };
  cells.forEach((cell, x) => {
    for (const [sheet, value] of Object.entries(cell)) {
      job[sheet][sheet === 'ground' ? GRID * MARGIN + x : x] = value;
    }
  });
  const { pixels } = paint(job);

  return { pixels, at: (x) => [...pixels.slice(x * 4, x * 4 + 4)] };
}

describe('the colours of the map', () => {
  const { pixels, at } = paintedCells([
    {},
    { open: 0 },
    { ground: 13 },
    { ground: 13, kinds: 16 },
    { shoreline: -10 },
    { shoreline: -200 },
  ]);

  it('paints a pixel for every cell of the strip', () => {
    expect(pixels).toHaveLength(GRID * ROWS * 4);
  });

  it('shades land by the sky it sees, and keeps the sun on it apart', () => {
    const [red, green, blue, lit] = at(0);

    expect([red, green, blue]).toEqual([224, 112, 44]);
    expect(lit).toBe(132);
    expect(at(1)[0]).toBe(24);
  });

  it('darkens every other terrace of bare ground, though never under trees', () => {
    expect(at(2)[0]).toBeLessThan(at(0)[0]);
    expect(at(2)[3]).toBeLessThan(at(0)[3]);
    expect(at(3)).toEqual(at(0));
  });

  it('leaves open water black, lit as the sun reaches it, and paints what floats', () => {
    expect(at(4)).toEqual([0, 0, 0, 200]);
    expect(at(5)).toEqual([250, 250, 250, 200]);
  });
});

import { describe, expect, it } from 'vitest';
import { ditheredStep, shadeAt, shadePixels } from '../../../../src/render/tiles/stone-shade.js';

const cave = { from: 100, to: 260, top: 120, bottom: 200, alphas: [0.2, 0.4, 0.2] };
const rows = Array.from({ length: 80 }, (_, i) => 120 + i);

// the first column of a row the shade has reached half its strength at
const startOf = (y) => {
  let x = cave.from;
  while (shadeAt(cave, x, y) < 0.12) {
    x += 1;
  }

  return x;
};

describe('a shade on the stone', () => {
  it('goes from one of its strengths to the next, along its length', () => {
    expect(shadeAt(cave, 180, 170)).toBeCloseTo(0.4, 2);
    expect(shadeAt(cave, 140, 170)).toBeCloseTo(0.3, 1);
    expect(shadeAt(cave, 99, 170)).toBe(0);
    expect(shadeAt(cave, 260, 170)).toBe(0);
  });

  it('gives way sooner on one course than on the next, so no side of it is a line', () => {
    expect(new Set(rows.slice(20, 70).map(startOf)).size).toBeGreaterThan(4);
  });

  it('is whole up to a side it is told a wall closes', () => {
    const closed = { ...cave, alphas: [0.4], ends: [0, 0], brow: 0 };

    expect(shadeAt(closed, 100, 120)).toBeCloseTo(0.4, 5);
    expect(shadeAt(closed, 259, 199)).toBeCloseTo(0.4, 5);
  });

  it('trades one step for the next a pixel at a time', () => {
    const steps = [0, 1, 2, 3].flatMap((y) => [0, 1, 2, 3].map((x) => ditheredStep(0.105, x, y)));

    expect(new Set(steps.map((step) => step.toFixed(2)))).toEqual(new Set(['0.07', '0.14']));
    expect(steps.reduce((sum, step) => sum + step, 0) / 16).toBeCloseTo(0.105, 2);
  });

  it('darkens each pixel by its own strength there, whole rows and columns at a time or not', () => {
    const [width, height] = [24, 18];
    const data = new Uint8ClampedArray(width * height * 4).fill(200);
    shadePixels({ data, width, height }, { shade: cave, color: '#000000', left: 96, top: 118 });

    for (let i = 0; i < width * height; i++) {
      const [x, y] = [96 + (i % width), 118 + Math.floor(i / width)];
      const expected = new Uint8ClampedArray([200 * (1 - ditheredStep(shadeAt(cave, x, y), x, y))]);
      expect(data[i * 4]).toBe(expected[0]);
    }
  });

  it('darkens stone alone, never the air beside it', () => {
    const data = new Uint8ClampedArray([200, 200, 200, 255, 0, 0, 0, 0]);
    const shade = { ...cave, alphas: [0.42], ends: [0, 0], brow: 0 };

    shadePixels({ data, width: 2, height: 1 }, { shade, color: '#000000', left: 160, top: 160 });

    expect(data[0]).toBeLessThan(130);
    expect([...data.slice(3)]).toEqual([255, 0, 0, 0, 0]);
  });
});

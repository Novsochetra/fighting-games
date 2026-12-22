import { describe, expect, it } from 'vitest';
import { averageLevels, peakLevels } from '../../../src/worldgen/levels.js';

const SIZE = 8;

const surfaceWith = (spots, base = 0) => {
  const surface = new Float32Array(SIZE * SIZE).fill(base);
  for (const [x, y, height] of spots) {
    surface[y * SIZE + x] = height;
  }

  return surface;
};

describe('the levels a ray skips what is lower by', () => {
  it('halves down to one cell that stands as high as the highest point', () => {
    const levels = peakLevels(
      surfaceWith([
        [5, 2, 40],
        [1, 6, 90],
      ]),
      SIZE,
    );

    expect(levels.map((level) => level.length)).toEqual([64, 16, 4, 1]);
    expect(levels.at(-1)[0]).toBe(90);
    expect(levels[2]).toEqual(Float32Array.from([0, 40, 90, 0]));
  });

  it('counts the corners beside a cell, round the edge of the map', () => {
    const [finest] = peakLevels(surfaceWith([[0, 0, 12]]), SIZE);
    const raised = [...finest.keys()].filter((index) => finest[index] === 12);

    expect(raised).toEqual([0, SIZE - 1, SIZE * (SIZE - 1), SIZE * SIZE - 1]);
  });

  it('never goes below the sea, where the water is what a ray meets', () => {
    const levels = peakLevels(surfaceWith([], -30), SIZE);

    expect(levels.every((level) => level.every((height) => height === 0))).toBe(true);
  });
});

describe('the smaller levels of a height texture', () => {
  it('averages four cells into one, each channel by itself', () => {
    const finest = Float32Array.from([1, 10, 2, 20, 3, 30, 6, 60]);
    const levels = averageLevels(finest, 2, 2);

    expect(levels[0]).toBe(finest);
    expect(levels[1]).toEqual(Float32Array.from([3, 30]));
  });

  it('keeps the mean of the whole map down to the last cell', () => {
    const finest = Float32Array.from({ length: SIZE * SIZE }, (_, i) => i);
    const levels = averageLevels(finest, SIZE, 1);

    expect(levels).toHaveLength(4);
    expect(levels[1].slice(0, 2)).toEqual(Float32Array.from([4.5, 6.5]));
    expect(levels.at(-1)[0]).toBe(31.5);
  });
});

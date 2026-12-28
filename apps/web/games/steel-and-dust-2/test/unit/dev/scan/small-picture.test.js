import { describe, expect, it } from 'vitest';
import { shrink } from '../../../../dev/scan/src/small-picture.js';

const RED = [255, 0, 0, 255];
const BLUE = [0, 0, 255, 255];

const pictureOf = (rows) => ({
  data: new Uint8ClampedArray(rows.flat(2)),
  width: rows[0].length,
});

describe('a canvas made as small as the game', () => {
  it('has one pixel for each block of the canvas', () => {
    const row = [RED, RED, BLUE, BLUE];
    const small = shrink(pictureOf([row, row]), 2);

    expect([small.width, small.height, small.finer]).toEqual([2, 1, 0]);
    expect([...small.pixels]).toEqual([...RED, ...BLUE]);
  });

  it('counts the blocks that hold something finer, and keeps their first pixel', () => {
    const small = shrink(
      pictureOf([
        [RED, RED, BLUE, BLUE],
        [RED, BLUE, BLUE, BLUE],
      ]),
      2,
    );

    expect(small.finer).toBe(1);
    expect([...small.pixels]).toEqual([...RED, ...BLUE]);
  });
});

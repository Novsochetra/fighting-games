import { describe, expect, it } from 'vitest';
import { turnOver } from '../../../src/photo/develop.js';

const row = (value) => Array(8).fill(value);

describe('the rows of a picture', () => {
  it('turn from the bottom up to the top down', () => {
    const pixels = Uint8Array.from([...row(1), ...row(2), ...row(3)]);

    expect([...turnOver(pixels, 2, 3)]).toEqual([...row(3), ...row(2), ...row(1)]);
  });
});

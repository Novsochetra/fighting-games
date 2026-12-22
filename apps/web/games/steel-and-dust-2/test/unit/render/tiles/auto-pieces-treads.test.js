import { describe, expect, it } from 'vitest';
import { halfPieces } from '../../../../src/render/tiles/auto-pieces.js';

const air = 0;

// a wall with a ledge half a block tall standing out of its first course on the right
const ROWS = [
  [air, air, air, air],
  [1, 1, 1, air],
  [1, 1, air, air],
  [1, 1, air, air],
  [1, 1, 1, 1],
];
const plain = { columns: 4, rows: 5, phase: 0, ownCourses: true, data: ROWS.flat() };
const layer = { ...plain, openTreads: true };

describe('a tread half a block tall beside a wall', () => {
  it('meets the upper half of the first course as a plain top', () => {
    expect(halfPieces(layer, 1, 1)).toMatchObject({ left: 't', right: 't' });
  });

  it('leaves the lower half of that course its open side', () => {
    expect(halfPieces(layer, 1, 2)).toMatchObject({ left: 't', right: 'r' });
  });

  it('keeps the plain top there on a grid that does not ask for it', () => {
    expect(halfPieces(plain, 1, 2)).toMatchObject({ left: 't', right: 't' });
  });
});

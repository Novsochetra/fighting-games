import { describe, expect, it } from 'vitest';
import { layFilled } from '../../../../src/render/tiles/strip-older.js';
import { drawnBy } from '../../../support/strip-kit.js';

const atlas = { recordingId: () => 'atlas' };
const laid = (piece, variant = 0) =>
  drawnBy((context) => layFilled(context, atlas, { piece, variant, x: 32, y: 64 })).draws;

describe('a piece of a strip kit for what reads the older layout', () => {
  it('is its clear rim over a cell of the kit’s fill, clear of its open sides', () => {
    expect(laid('tl')).toEqual([
      ['atlas', 4, 50, 12, 14, 36, 66],
      ['atlas', 0, 16, 16, 16, 32, 64],
    ]);
    expect(laid('b', 2)[0]).toEqual(['atlas', 32, 48, 16, 12, 32, 64]);
  });

  it('is the fill alone, or what hangs alone, where it has no rim', () => {
    expect(laid('c', 3)).toEqual([['atlas', 48, 48, 16, 16, 32, 64]]);
    expect(laid('hang')).toHaveLength(1);
  });
});

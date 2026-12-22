import { describe, expect, it } from 'vitest';
import { ditherCells } from '../../../../src/render/scene/dither-edge.js';

describe('a soft edge between two scenes', () => {
  const edge = { line: 200, width: 64 };
  const before = ditherCells({ ...edge, keep: 'before' });
  const after = ditherCells({ ...edge, keep: 'after' });
  const key = ([x, y]) => `${x},${y}`;

  it('shares every cell across its width between the two sides, none twice', () => {
    const all = new Set([...before, ...after].map(key));

    expect(all.size).toBe(before.length + after.length);
    expect(all.size).toBe((64 / 4) * (216 / 4));
  });

  it('gives the side before the line most of the cells on its own side', () => {
    const left = (cells) => cells.filter(([x]) => x < 184).length;

    expect(left(before)).toBeGreaterThan(left(after) * 3);
  });
});

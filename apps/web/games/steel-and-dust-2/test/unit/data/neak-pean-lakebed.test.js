import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { NP_HOIST } from '../../../src/data/backdrops/neak-pean-hoist.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const { layers } = NP_HOIST.shaft;
const bed = layers.find(({ name }) => name === 'ride/np-hoist-lakebed');
const { alpha, width, height } = readPngAlpha(`${folder}${bed.name}.png`);
// the wall's columns the open pit takes, which is dug through the bed
const PIT = [300, 368];
const columns = Array.from({ length: width }, (_, x) => x).filter(
  (x) => x < PIT[0] - 8 || x >= PIT[1] + 8,
);

const topIn = (x) => {
  let row = 0;
  while (row < height && alpha(x, row) === 0) {
    row++;
  }

  return row;
};

describe('the bed the pools stand in, over the shaft of the hoist', () => {
  it('comes down onto the first row of the wall, and goes along with it', () => {
    expect(bed.from).toBe(-height);
    expect(bed.x).toBe(layers[0].x);
    expect(bed.join).toBe(true);
  });

  it('lies over the straight end of the lake, wherever the pit is not', () => {
    for (const x of columns) {
      expect(topIn(x), `column ${x}`).toBeLessThan(height);
      expect(alpha(x, height - 1), `column ${x}`).toBe(255);
    }
  });

  it('rises and sinks along the lake, never on a level line', () => {
    const tops = columns.map(topIn);
    const longest = tops.reduce(
      ({ best, run }, top, i) => {
        const next = top === tops[i - 1] ? run + 1 : 1;

        return { best: Math.max(best, next), run: next };
      },
      { best: 0, run: 0 },
    );

    expect(Math.max(...tops) - Math.min(...tops)).toBeGreaterThan(12);
    expect(longest.best).toBeLessThan(48);
  });

  it('leaves the pit open', () => {
    for (let x = PIT[0]; x < PIT[1]; x++) {
      expect(alpha(x, height - 1), `column ${x}`).toBe(0);
    }
  });
});

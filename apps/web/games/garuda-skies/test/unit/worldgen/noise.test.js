import { describe, expect, it } from 'vitest';
import { fractal, noise, ridges } from '../../../src/worldgen/noise.js';
import { islets } from '../../../src/worldgen/recipes/islets.js';

const SPOTS = [0.013, 0.27, 0.5, 0.731, 0.999];

const field = { period: 7, octaves: 4, salt: 11 };

describe('the noise the land is made of', () => {
  it.each([
    ['fractal', (x, y) => fractal(x, y, field)],
    ['ridges', (x, y) => ridges(x, y, field)],
    [
      'islets',
      (x, y) =>
        islets(x, y, {
          cells: 9,
          salt: 1,
          chance: 1,
          wide: [0.02, 0.05],
          tall: [50, 90],
          floor: 0,
        }),
    ],
  ])('%s meets itself across the tile’s edge', (_name, at) => {
    for (const spot of SPOTS) {
      expect(at(spot + 1, spot)).toBeCloseTo(at(spot, spot), 6);
      expect(at(spot, spot - 1)).toBeCloseTo(at(spot, spot), 6);
    }
  });

  it('wraps a lattice every period', () => {
    expect(noise(2.3 + 8, 5.6 - 8, 8, 3)).toBeCloseTo(noise(2.3, 5.6, 8, 3), 6);
  });
});

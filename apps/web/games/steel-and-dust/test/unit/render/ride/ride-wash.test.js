import { describe, expect, it } from 'vitest';
import { drawWash } from '../../../../src/render/ride/ride-wash.js';

function washed(art, progress) {
  const alphas = [];
  const painter = {
    alpha: (value) => {
      alphas.push(value);

      return painter;
    },

    use: () => painter,
    rect: () => painter,
  };
  drawWash(painter, { art, progress, colors: { wash: '#000' } });

  return alphas[0] ?? null;
}

describe('the light on the way down', () => {
  it('is dimmest halfway and back as the heroes land', () => {
    expect(washed({ wash: 0.2 }, 0.5)).toBeCloseTo(0.2);
    expect(washed({ wash: 0.2 }, 1)).toBeCloseTo(0);
  });

  it('stays as it is for a ride without a wash', () => {
    expect(washed({}, 0.5)).toBeNull();
    expect(washed(null, 0.5)).toBeNull();
  });
});

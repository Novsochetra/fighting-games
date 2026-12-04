import { describe, expect, it } from 'vitest';
import { drawShaft } from '../../../../src/render/ride/shaft.js';

const image = { width: 384, height: 216 };
const layer = (extra = {}) => ({ name: 'vista', picture: { ready: true, image }, ...extra });

// the alpha each copy of the layer is laid at, at this share of the ride
function laidAlphas(shaftLayer, progress) {
  const alphas = [];
  const context = {
    globalAlpha: 1,

    drawImage() {
      alphas.push(this.globalAlpha);
    },
  };
  const layout = { progress, scroll: 216, direction: 1, shaftHeight: 216, travel: 432 };
  drawShaft({ context }, { art: { shaft: { layers: [shaftLayer] } }, layout, plane: 'back' });

  return alphas;
}

describe('a shaft layer that fades over the ride', () => {
  it('comes in, holds, and goes out again by its `fade` shares', () => {
    const fading = layer({ fade: [0, 0.2, 0.8, 1] });

    expect(laidAlphas(fading, 0)).toEqual([]);
    expect(laidAlphas(fading, 0.1)[0]).toBeCloseTo(0.5);
    expect(laidAlphas(fading, 0.5)).toEqual([1]);
    expect(laidAlphas(fading, 0.9)[0]).toBeCloseTo(0.5);
    expect(laidAlphas(fading, 1)).toEqual([]);
  });

  it('shows whole all the way without one', () => {
    expect(laidAlphas(layer(), 0)).toEqual([1]);
    expect(laidAlphas(layer(), 1)).toEqual([1]);
  });
});

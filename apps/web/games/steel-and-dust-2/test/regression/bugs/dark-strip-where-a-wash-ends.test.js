import { expect, it } from 'vitest';
import { drawWash } from '../../../src/render/lights/washes.js';

// a canvas takes no alpha under 0 and goes on with the last one, so the last columns of a cave's shade
// that fades to nothing stood at the screen's left edge at full strength
it('never asks for less than nothing where a wash fades out at the edge of the screen', () => {
  const alphas = [];
  const painter = {
    context: {},
    use: () => painter,
    rect: () => painter,

    alpha: (value) => {
      alphas.push(value);

      return painter;
    },
  };
  const wash = { from: 0, to: 112, top: 0, bottom: 216, alpha: 0.3, alphaTo: 0 };

  for (let cameraX = 90; cameraX < 112; cameraX += 0.5) {
    drawWash(painter, { wash, color: 'dark', cones: [], cameraX, lit: false });
  }

  expect(alphas.length).toBeGreaterThan(0);
  expect(Math.min(...alphas)).toBeGreaterThanOrEqual(0);
});

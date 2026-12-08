import { describe, expect, it } from 'vitest';
import { drawLampDiscs } from '../../../../src/render/scene/ambient/fog-tide-lights.js';

const recorder = () => {
  const rects = [];
  const painter = {
    rects,
    use: () => painter,
    alpha: () => painter,
    rect: (...args) => rects.push(args) && painter,
  };

  return painter;
};

describe('a lamp in the drawn fog tide', () => {
  it('glows through only the first of the fog', () => {
    const glowAt = (offset) => {
      const painter = recorder();
      const effect = { lamps: [[offset, 100]] };
      drawLampDiscs(painter, { front: 200, effect, cameraX: 0, tick: 0, share: 1, amber: 'a' });

      return painter.rects.length;
    };

    expect(glowAt(220)).toBeGreaterThan(0);
    expect(glowAt(300)).toBe(0);
    expect(glowAt(150)).toBe(0);
  });
});

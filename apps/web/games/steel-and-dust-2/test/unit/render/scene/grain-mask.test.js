import { describe, expect, it } from 'vitest';
import { hasCome } from '../../../../src/render/scene/grain-mask.js';

const WIDTH = 160;
const shareAt = (x) => {
  const rows = Array.from({ length: 216 }, (_, y) => hasCome(x, y, WIDTH));

  return rows.filter(Boolean).length / rows.length;
};

describe('the band where two skies trade pixels', () => {
  it('is all the old one at its left end and all the new one at its right', () => {
    expect(shareAt(2)).toBe(0);
    expect(shareAt(WIDTH - 3)).toBe(1);
    expect(shareAt(WIDTH / 2)).toBeGreaterThan(0.2);
    expect(shareAt(WIDTH / 2)).toBeLessThan(0.8);
  });

  it('is drawn out in rags along the wind, not sprinkled', () => {
    const middle = (x, y) => hasCome(x, y, WIDTH);
    let across = 0;
    let down = 0;
    for (let y = 0; y < 215; y++) {
      for (let x = 60; x < 100; x++) {
        across += middle(x, y) === middle(x + 1, y);
        down += middle(x, y) === middle(x, y + 1);
      }
    }

    expect(across).toBeGreaterThan(down);
    expect(across / (215 * 40)).toBeGreaterThan(0.8);
  });
});

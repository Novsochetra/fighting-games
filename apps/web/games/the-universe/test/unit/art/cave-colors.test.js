import { describe, expect, it } from 'vitest';
import { caveColors, mossTint } from '../../../src/art/cave-colors.js';

describe('the colors of a cave', () => {
  it('has three lights, a pool and a stone for each kind', () => {
    ['crystal', 'glow', 'ice', 'lava'].forEach((kind) => {
      const { lamps, pool, stone } = caveColors({ kind, hue: 0.5 });
      expect(lamps).toHaveLength(3);
      expect([...lamps.flat(), ...pool, ...stone].every((part) => part >= 0)).toBe(true);
    });
  });

  it('gives moss the hue of the leaves outside', () => {
    const [red, green, blue] = mossTint(0.33);
    expect(green).toBeGreaterThan(red);
    expect(green).toBeGreaterThan(blue);
  });
});

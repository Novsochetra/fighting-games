import { describe, expect, it } from 'vitest';
import { MATCH_SIZE, ditherPair, paletteMatch } from '../../../src/worldgen/palette-match.js';

const DARK = [0, 0, 0];
const NEAR = [0.1, 0, 0];
const FAR = [0.5, 0, 0];

describe('the two palette tones a colour is dithered from', () => {
  it('needs no dither for a colour the palette has', () => {
    expect(ditherPair(NEAR, [DARK, NEAR])).toEqual({ nearest: 1, partner: 1, share: 0 });
  });

  it('mixes both alike for a colour midway between them', () => {
    const { nearest, partner, share } = ditherPair([0.05, 0, 0], [DARK, NEAR]);

    expect([nearest, partner].sort()).toEqual([0, 1]);
    expect(share).toBeCloseTo(0.5, 6);
  });

  it('takes less of the partner the closer the colour is to the nearest tone', () => {
    const { nearest, partner, share } = ditherPair([0.025, 0, 0], [DARK, NEAR]);

    expect([nearest, partner]).toEqual([0, 1]);
    expect(share).toBeCloseTo(0.25, 6);
  });

  it('never mixes tones so far apart that the dots would show', () => {
    expect(ditherPair([0.24, 0, 0], [DARK, FAR])).toEqual({ nearest: 0, partner: 0, share: 0 });
  });

  it('answers every colour the shaders ask for with entries of the palette', () => {
    const { cells } = paletteMatch({
      colors: [
        [0, 0, 0],
        [255, 255, 255],
      ],
    });
    const entries = cells.filter((_, i) => i % 4 < 2);
    const shares = cells.filter((_, i) => i % 4 === 2);

    expect(cells).toHaveLength(MATCH_SIZE ** 3 * 4);
    expect([...cells.slice(0, 3)]).toEqual([0, 0, 0]);
    expect([...cells.slice(-4, -1)]).toEqual([1, 1, 0]);
    expect(entries.every((entry) => entry <= 1)).toBe(true);
    expect(shares.every((share) => share <= 127)).toBe(true);
  });
});

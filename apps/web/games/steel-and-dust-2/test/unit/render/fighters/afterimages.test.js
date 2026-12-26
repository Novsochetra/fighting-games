import { describe, expect, it } from 'vitest';
import { imageAlpha } from '../../../../src/render/fighters/afterimages.js';

describe('imageAlpha', () => {
  it('fades an image all the way, a coloured one the stronger', () => {
    expect(imageAlpha({ life: 12 })).toBeCloseTo(0.28);
    expect(imageAlpha({ life: 6, color: 'gold' })).toBeCloseTo(0.25);
  });

  it('keeps a crisp image solid until its last ticks', () => {
    expect(imageAlpha({ life: 9, crisp: true })).toBe(imageAlpha({ life: 4, crisp: true }));
    expect(imageAlpha({ life: 1, crisp: true })).toBeLessThan(0.3);
  });
});

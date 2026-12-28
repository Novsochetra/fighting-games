import { describe, expect, it } from 'vitest';
import { mixColors, shadeColor } from '../../../src/lib/color.js';

describe('color helpers', () => {
  it('lightens toward white and darkens toward black', () => {
    expect(shadeColor('#804020', 0.5)).toBe('#c0a090');
    expect(shadeColor('#804020', -0.5)).toBe('#402010');
    expect(shadeColor('#804020', 0)).toBe('#804020');
  });

  it('mixes two colours by a share of the way', () => {
    expect(mixColors('#000000', '#ff8040', 0)).toBe('#000000');
    expect(mixColors('#000000', '#ff8040', 0.5)).toBe('#804020');
    expect(mixColors('#000000', '#ff8040', 1)).toBe('#ff8040');
  });
});

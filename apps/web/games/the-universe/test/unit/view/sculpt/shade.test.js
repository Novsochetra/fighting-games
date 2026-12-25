import { describe, expect, it } from 'vitest';
import { openness } from '../../../../src/view/sculpt/shade.js';

const HEAD = [{ at: [0, 1.7, 0], size: 0.25 }];

describe('the shade in the folds', () => {
  it('is darker under the block that hides the sky than above it', () => {
    expect(openness([0.2, 1.4, 0], [0, 1, 0], HEAD)).toBeLessThan(0.9);
    expect(openness([0, 2, 0], [0, 1, 0], HEAD)).toBe(1);
  });
});

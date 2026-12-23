import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../../src/art/colors.js';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { washOf } from '../../../../src/render/fighters/hit-wash.js';

const { ap, guardian, knife, yeak } = ENEMY_TYPES;

describe('the colour of a blow over whoever takes it', () => {
  it('covers a raider, and a boss of his own size', () => {
    for (const type of [knife, guardian]) {
      expect(washOf(type, COLORS.white)).toBe(1);
      expect(washOf(type, COLORS.gold)).toBe(1);
    }
  });

  it('is a thin white over a giant, whose gold is an edge round him', () => {
    expect(washOf(yeak, COLORS.white)).toBeLessThan(0.5);
    expect(washOf(yeak, COLORS.gold)).toBe(0);
  });

  // Bug: most blows of a fight with her leave her as she is, and each turned her head and her hair one
  // flat yellow, her face and her tells with it
  it('leaves the face of the Ap to see through the gold', () => {
    expect(washOf(ap, COLORS.gold)).toBeGreaterThan(0.2);
    expect(washOf(ap, COLORS.gold)).toBeLessThan(0.5);
  });
});

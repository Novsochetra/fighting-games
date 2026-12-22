import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../../src/art/colors.js';
import { crushedLook } from '../../../../src/render/fighters/crushed-look.js';

describe('a boss a pier has come down on', () => {
  const lookAfter = (ticks) => crushedLook({ crushedAt: 100 }, 100 + ticks);

  it('is a flat flash for three ticks, then himself with a gold rim, then as he was', () => {
    expect([0, 2].map((ticks) => lookAfter(ticks).tint)).toEqual([COLORS.white, COLORS.white]);
    expect(lookAfter(3)).toEqual({ tint: null, rim: COLORS.gold });
    expect(lookAfter(18)).toEqual({ tint: null, rim: null });
  });

  it('is nobody no pier has touched', () => {
    expect(crushedLook({}, 0)).toEqual({ tint: null, rim: null });
  });
});

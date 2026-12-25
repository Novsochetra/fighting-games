import { describe, expect, it } from 'vitest';
import { caveName, themeOf } from '../../../../src/land/cave/theme.js';
import { Rng } from '../../../../src/sim/core.js';

const kindsOf = (planet) =>
  new Set(Array.from({ length: 60 }, (_, i) => themeOf(planet, new Rng(i, 1)).kind));

describe('the look of a cave', () => {
  it('follows its world', () => {
    expect([...kindsOf({ T: 200, water: 1 })]).toEqual(['ice']);
    expect([...kindsOf({ T: 600, water: 0 })]).toEqual(['lava']);
    expect([...kindsOf({ T: 288, stage: 0, water: 1 })]).toEqual(['crystal']);
    expect(kindsOf({ T: 288, stage: 4, water: 1 })).toEqual(new Set(['glow', 'crystal']));
  });

  it('has a name to show', () => {
    expect(caveName({ kind: 'glow' })).toBe('Glowing cave');
  });
});

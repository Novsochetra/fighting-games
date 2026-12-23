import { describe, expect, it } from 'vitest';
import { CROSSING_AIR } from '../../../src/data/backdrops/beng-mealea-crossing-air.js';
import { CROSSING_PIECES } from '../../../src/data/backdrops/beng-mealea-crossing-pieces.js';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';

describe('the air of the Moat Crossing', () => {
  const trails = CROSSING_AIR.filter(({ kind }) => kind === 'seaTrails');

  // a trail is skipped without a word where its road has no color for it: the mist, the wind and the
  // birds of the crossing were once laid out and never drawn
  it('has a color of its road for all that goes by, so it is drawn', () => {
    const { ambient } = PAINTED_THEMES.bengMealea;

    expect(trails.length).toBeGreaterThan(0);
    for (const { color } of trails) {
      expect(ambient).toHaveProperty(color);
    }
  });

  it('has every picture it plays among those the zone loads', () => {
    const played = trails.flatMap((effect) => effect.trails.flatMap(({ frames }) => frames));

    expect(CROSSING_PIECES.fx).toEqual(expect.arrayContaining(played));
  });
});

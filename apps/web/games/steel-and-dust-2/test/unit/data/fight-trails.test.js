import { describe, expect, it } from 'vitest';
import { HEAVY_ART } from '../../../src/art/heavy-fx/index.js';
import { FIGHT_TRAILS } from '../../../src/data/fight-trails/index.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { frameCount } from '../../../src/data/hero-sprites.js';
import { heroById } from '../../../src/data/heroes.js';
import { heroMoves } from '../../../src/data/styles/index.js';

const trails = Object.entries(FIGHT_TRAILS);
const movesOf = (heroId) => heroMoves(heroId, heroById(heroId).weapon);

describe('the trails of the heroes who have their own', () => {
  it.each(trails)('%s leaves one in every move of his, and in no other', (heroId, trail) => {
    expect(Object.keys(trail.moves).sort()).toEqual(Object.keys(movesOf(heroId)).sort());
  });

  it.each(trails)('%s draws them from strips there are', (heroId, trail) => {
    for (const [id, { sweep, burst, shadowFrame }] of Object.entries(trail.moves)) {
      const sprites = [sweep?.sprite, burst].filter(Boolean);
      sprites.forEach((sprite) => expect(FX_SPRITES[sprite], `${id} ${sprite}`).toBeDefined());
      if (shadowFrame) {
        expect(shadowFrame[1], id).toBeLessThan(frameCount(shadowFrame[0]));
      }
    }
  });

  it.each(trails)('%s has the metal his shadows are cast in', (heroId) => {
    const { fresh, cooled } = HEAVY_ART[heroId].statue;
    expect(fresh).toHaveLength(5);
    expect(cooled).toHaveLength(5);
  });
});

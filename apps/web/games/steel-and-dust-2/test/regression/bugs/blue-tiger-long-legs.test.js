import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HERO_ATLAS } from '../../../src/data/hero-atlas/index.js';
import { heroMoves } from '../../../src/data/styles/index.js';
import { strikeSprite } from '../../../src/sim/hero-animation.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;

const pieceOf = ([strip, frame]) => {
  const [, frames] = HERO_ATLAS.bluetiger[strip];
  const [, , width, height] = frames[frame];

  return { width, height };
};

const struck = (id) => pieceOf(strikeSprite(heroMoves('bluetiger', 'fists')[id]));

// Bug: he slid through his dash in the splits, empty-handed and with no shadow behind him, and his
// leg grew by half in his air kicks
describe('Blue Tiger, drawn as himself', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('kicks from a jump no further than his leg is long', () => {
    const { width, height } = struck('AL');

    expect(width).toBeLessThan(height * 1.25);
  });

  it.each([
    ['rising kick, before its arc', () => pieceOf(['air_rising_cut', 1])],
    ['dive kick', () => struck('ADK')],
  ])('keeps his %s no wider than he stands tall', (_kick, piece) => {
    expect(piece().width).toBeLessThan(pieceOf(['idle', 0]).height);
  });

  it('pushes off, flies, and brakes in his dash, with shadows behind him', () => {
    const game = createPlayingGame({ settings: { hero: 'bluetiger' } });
    runTicks(game, 30);
    tap(game, 'dash');

    const frames = new Set();
    let shadows = 0;
    while (game.player.state === 'dash') {
      frames.add(game.player.dashFrame);
      shadows = Math.max(shadows, game.player.afterimages.length);
      runTicks(game, 1);
    }

    expect([...frames]).toEqual([0, 1, 2, 3]);
    expect(shadows).toBeGreaterThan(1);
  });
});

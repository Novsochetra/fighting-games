import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HERO_ATLAS } from '../../../src/data/hero-atlas/index.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;

const piecesOf = (strip) =>
  HERO_ATLAS.nightviper[strip][1].map(([, , width, height]) => ({ width, height }));

// Bug: she slid through her whole dash in one stiff picture, down on the road in the splits
describe("Night Viper's dash", () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('never drops her into the splits', () => {
    const [standing] = piecesOf('idle');
    const widest = Math.max(...piecesOf('dash').map(({ width }) => width));

    expect(widest).toBeLessThan(standing.height * 1.1);
  });

  it('pushes off, flies, strides and brakes', () => {
    const game = createPlayingGame({ settings: { hero: 'nightviper' } });
    runTicks(game, 30);
    tap(game, 'dash');

    const frames = new Set();
    while (game.player.state === 'dash') {
      frames.add(game.player.dashFrame);
      runTicks(game, 1);
    }

    expect([...frames]).toEqual([0, 1, 2, 3]);
  });
});

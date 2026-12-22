import { afterEach, describe, expect, it } from 'vitest';
import { coverTaken, createCovers, hideBehind } from '../../../src/sim/hazards/covers.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const TELL = { sprite: 'tuft', period: 120, burst: 'leaves' };

function coverGame(share) {
  Math.random = () => share;

  const game = createPlayingGame();
  game.stage.waveIndex = 0;
  game.covers = createCovers([
    { x: 300, y: 184, halfWidth: 20, height: 40 },
    { x: 500, y: 184, halfWidth: 16, height: 36 },
  ]);

  hideBehind(game, { kind: 'assassin', cover: [300, 500], tell: TELL });

  return game;
}

describe('a wave that may hide at any of several covers', () => {
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('picks one of them each play, by chance', () => {
    const picked = [0.1, 0.9].map((share) =>
      coverGame(share).covers.findIndex((cover) => cover.hider),
    );

    expect(picked).toEqual([0, 1]);
  });

  it('counts its raider as hidden whichever of them he took', () => {
    const game = coverGame(0.9);

    expect(coverTaken(game, [300, 500])).toBe(true);
    expect(coverTaken(game, 300)).toBe(false);
  });
});

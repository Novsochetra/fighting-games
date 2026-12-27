import { describe, expect, it } from 'vitest';
import { BLOSSOMRONIN_FIGHT_TRAIL } from '../../../src/data/fight-trails/blossomronin.js';
import { heroAnimation } from '../../../src/sim/hero-animation.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const [PUSH, FLY, LAND, BRAKE] = [0, 1, 2, 3];
// a shadow has lost one tick by the time the tick it was left in is over
const NEW_SHADOW_LIFE = BLOSSOMRONIN_FIGHT_TRAIL.shadowLife - 1;

function dashOf(hero) {
  const game = createPlayingGame({ settings: { hero } });
  runTicks(game, 30);
  tap(game, 'dash');

  const ticks = [];
  while (game.player.state === 'dash') {
    const [strip, frame] = heroAnimation(game.player);
    const leftShadow = game.player.afterimages.some(({ life }) => life === NEW_SHADOW_LIFE);
    ticks.push({ strip, frame, leftShadow });
    runTicks(game, 1);
  }

  return ticks;
}

const shadowedFrames = (hero) =>
  new Set(
    dashOf(hero)
      .filter(({ leftShadow }) => leftShadow)
      .map(({ frame }) => frame),
  );

describe('Blossom Ronin dash that slid over the road in one frozen split', () => {
  it('pushes off, flies, lands on his front foot and brakes', () => {
    const ticks = dashOf('blossomronin');
    expect(ticks.every(({ strip }) => strip === 'dash')).toBe(true);
    expect([...new Set(ticks.map(({ frame }) => frame))]).toEqual([PUSH, FLY, LAND, BRAKE]);
  });

  it('leaves pink shadows as he flies, and none as he brakes, where they stood in front of him', () => {
    const shadowed = shadowedFrames('blossomronin');
    expect(shadowed.has(FLY)).toBe(true);
    expect(shadowed.has(BRAKE)).toBe(false);
  });

  it('leaves the shadows of Blue Tiger as he brakes', () => {
    expect(shadowedFrames('bluetiger').has(BRAKE)).toBe(true);
  });
});

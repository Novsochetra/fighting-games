import { afterEach, describe, expect, it } from 'vitest';
import { thinkSlinger } from '../../../src/sim/brains/enemy/slinger.js';
import { currentZone } from '../../../src/sim/stage/mission.js';
import { createLootGame, spawnEnemy } from '../../support/loot-game.js';

function throwsFrom(over, { zone = {}, type = {} } = {}) {
  const { game } = createLootGame();
  Object.assign(currentZone(game), zone);
  const slinger = spawnEnemy(game, 'sling', game.player.x + 90);
  Object.assign(slinger, { y: game.player.y - over, hasToken: true, facing: -1 });
  slinger.def = { ...slinger.def, ...type };
  slinger.ai.cooldown = 0;
  thinkSlinger(game, slinger, { distance: 90, playerDown: false });

  return slinger.move?.id === 'toss';
}

describe('how far down a slinger throws', () => {
  afterEach(() => {
    const { game } = createLootGame();
    delete currentZone(game).throwsDown;
  });

  it('is no more than 50, on any road that does not say', () => {
    expect(throwsFrom(48)).toBe(true);
    expect(throwsFrom(56)).toBe(false);
  });

  it('is as far as his zone says, or his type', () => {
    expect(throwsFrom(56, { zone: { throwsDown: 70 } })).toBe(true);
    expect(throwsFrom(72, { zone: { throwsDown: 70 } })).toBe(false);
    expect(throwsFrom(100, { type: { throwsDown: 130 } })).toBe(true);
  });

  it('is never further up', () => {
    expect(throwsFrom(-56, { zone: { throwsDown: 70 } })).toBe(false);
  });
});

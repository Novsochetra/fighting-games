import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { thinkMelee } from '../../../src/sim/brains/enemy/melee.js';
import { thinkSlinger } from '../../../src/sim/brains/enemy/slinger.js';
import { createLootGame, spawnEnemy } from '../../support/loot-game.js';

const originalRandom = Math.random;

// a raider with an attack token `distance` ahead of the hero and `rise` over him, thinking once
function thought(think, kind, { distance, rise = 0, def = {} }) {
  const { game } = createLootGame();
  const raider = spawnEnemy(game, kind, game.player.x + distance);
  raider.def = { ...raider.def, ...def };
  Object.assign(raider, { facing: -1, hasToken: true, y: game.player.y - rise });
  raider.ai.cooldown = 0;
  think(game, raider, { distance, playerDown: false });

  return raider;
}

describe('how far off a raider fights', () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  const lungesFrom = (def) =>
    [38, 60, 100, 150, 170].filter(
      (distance) =>
        thought(thinkMelee, 'grunt', { distance, def: { ...def, range: 20 } }).state === 'attack',
    );

  it('is a short lunge, or the lunge range of his type', () => {
    const lunge = { lunge: true, lungeMove: 'lunge' };

    expect(lungesFrom(lunge)).toEqual([60]);
    expect(lungesFrom({ ...lunge, lungeRange: [48, 165] })).toEqual([60, 100, 150]);
  });

  it('is as far as he circles while he waits, by his type if it says', () => {
    const waiting = (def) => {
      const { game } = createLootGame();
      const raider = spawnEnemy(game, 'grunt', game.player.x + 60);
      raider.def = { ...raider.def, ...def };
      raider.ai.spacing = 60;
      thinkMelee(game, raider, { distance: 60, playerDown: false });

      return raider.ai.spacing;
    };

    expect([waiting({}), waiting({ spacing: [70, 130] })]).toEqual([40, 70]);
  });

  it('is on his own level for a slinger, or down off a wall top for one who throws down', () => {
    const throwsFrom = (def) =>
      [0, 40, 64, 120].filter(
        (rise) => thought(thinkSlinger, 'sling', { distance: 90, rise, def }).state === 'attack',
      );

    expect(throwsFrom({})).toEqual([0, 40]);
    expect(throwsFrom({ throwsDown: 130 })).toEqual([0, 40, 64, 120]);
  });
});

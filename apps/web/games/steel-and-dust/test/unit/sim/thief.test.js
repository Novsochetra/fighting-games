import { describe, expect, it } from 'vitest';
import { thinkThief } from '../../../src/sim/brains/enemy/thief.js';
import { createLootGame, piece, spawnEnemy } from '../../support/loot-game.js';

function thiefGame(x = 200) {
  const { game } = createLootGame();
  game.camera.x = 0;
  game.arena = null;
  game.player.x = 100;
  const thief = spawnEnemy(game, 'macaque', x);

  return { game, thief };
}

describe("the Thief Monkey's brain", () => {
  it('fights as any raider does while nothing lies on the road', () => {
    const { game, thief } = thiefGame();
    expect(thinkThief(game, thief)).toBe(false);
  });

  it('runs to the loot, and snatches it once its hands are on it', () => {
    const { game, thief } = thiefGame();
    game.loot = [piece({ x: 150, landed: true })];
    expect(thinkThief(game, thief)).toBe(true);
    expect({ state: thief.state, facing: thief.facing }).toEqual({ state: 'walk', facing: -1 });
    expect(thief.vx).toBeLessThan(0);
    thief.x = 153;
    thinkThief(game, thief);
    expect(thief.move.id).toBe('steal');
  });

  it('runs away from the hero with what it took, and is gone at the screen edge', () => {
    const { game, thief } = thiefGame();
    const coin = piece({ carrier: thief });
    thief.ai.loot = coin;
    game.loot = [coin];
    thinkThief(game, thief);
    expect(thief.facing).toBe(1);
    expect(thief.vx).toBeGreaterThan(0);
    thief.x = 380;
    thinkThief(game, thief);
    expect(thief.removed).toBe(true);
    expect(game.loot).toEqual([]);
  });
});

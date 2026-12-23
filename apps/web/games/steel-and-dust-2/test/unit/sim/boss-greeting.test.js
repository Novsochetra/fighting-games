import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { KHAN_KIT } from '../../../src/data/enemies/boss-kits/khan.js';
import { thinkKitBoss } from '../../../src/sim/brains/enemy/boss-kit.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const KIT = { ...KHAN_KIT, greeting: 'warHorn' };

describe('a boss with a greeting', () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('opens the fight with it, before anything else, and once', () => {
    const game = createPlayingGame();
    spawnEnemy(game, 'khan', 1);
    const khan = game.fighters.find((fighter) => fighter.kind === 'khan');
    Object.assign(khan, { entering: false, x: game.player.x + 30, facing: -1 });
    khan.ai.cooldown = 0;
    thinkKitBoss(game, khan, { kit: KIT, distance: 30 });
    expect(khan.move.id).toBe('warHorn');

    Object.assign(khan, { state: 'idle', move: null });
    khan.ai.cooldown = 0;
    thinkKitBoss(game, khan, { kit: KIT, distance: 30 });
    expect(KHAN_KIT.close.moves).toContain(khan.move.id);
  });
});

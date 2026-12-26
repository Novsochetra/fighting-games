import { afterEach, describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { thinkMelee } from '../../../src/sim/brains/enemy/melee.js';
import { blocksHit } from '../../../src/sim/combat/guard.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const LIGHT = { damage: 7 };

function bearer(fields = {}) {
  const raider = {
    x: 100,
    y: 200,
    facing: -1,
    state: 'idle',
    def: { shield: true, shieldTop: 16 },
  };

  return Object.assign(raider, fields);
}

const hero = (fields = {}) => ({ x: 80, y: 200, airborne: false, ...fields });

function thinking(distance, roll) {
  const game = createPlayingGame();
  const raider = spawnRaiderAt(game, 'prow', { x: game.player.x + distance, y: game.player.y });
  Object.assign(raider, { hasToken: true, facing: -1 });
  raider.ai.cooldown = 0;
  Math.random = () => roll;
  thinkMelee(game, raider, { distance, playerDown: false });

  return raider.move?.id ?? null;
}

afterEach(() => {
  Math.random = originalRandom;
});

describe('a shield with a top', () => {
  it('stops a blow from the front, from the road or a low hop', () => {
    expect(blocksHit(hero(), bearer(), LIGHT)).toBe(true);
    expect(blocksHit(hero({ airborne: true, y: 190 }), bearer(), LIGHT)).toBe(true);
  });

  it('lets one past from a hero as high as it', () => {
    expect(blocksHit(hero({ airborne: true, y: 184 }), bearer(), LIGHT)).toBe(false);
  });

  it('keeps a shield with no top up against a jump', () => {
    const bulwark = bearer({ def: { shield: true } });

    expect(blocksHit(hero({ airborne: true, y: 150 }), bulwark, LIGHT)).toBe(true);
  });

  it('is down late in the swing and up for the whole charge', () => {
    const swinging = bearer({ state: 'attack', move: ENEMY_MOVES.prowSwing, moveTime: 30 });
    const charging = bearer({ state: 'attack', move: ENEMY_MOVES.prowRush, moveTime: 45 });

    expect(blocksHit(hero(), swinging, LIGHT)).toBe(false);
    expect(blocksHit(hero(), charging, LIGHT)).toBe(true);
  });
});

describe('the Prow Bearer with his turn to strike', () => {
  it('swings at a hero in reach, and charges one from 40 to 110 away', () => {
    expect(thinking(32, 1)).toBe('prowSwing');
    expect(thinking(42, 0.039)).toBe('prowRush');
    expect(thinking(108, 0.039)).toBe('prowRush');
    expect(thinking(112, 0.039)).toBe(null);
    expect(thinking(60, 0.041)).toBe(null);
  });
});

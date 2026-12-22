import { describe, expect, it } from 'vitest';
import { reviveHero } from '../../../../src/sim/stage/revive.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { ROAD, yeakGame } from '../../../support/yeak-game.js';

describe('a hero getting up where they fell', () => {
  it('throws back a raider close by, but not a giant who stands in the water', () => {
    const { game, boss } = yeakGame({ at: 160, hero: 120 });
    const raider = spawnRaiderAt(game, 'knife', { x: 80, y: ROAD });
    reviveHero(game, game.player);

    expect(raider).toMatchObject({ state: 'juggle', airborne: true, vx: -3 });
    expect(boss.state).not.toBe('juggle');
    expect(boss.airborne).toBeFalsy();
  });

  it('is whole again, and safe while getting up', () => {
    const { game } = yeakGame({ at: 380, hero: 120 });
    game.player.hp = 0;
    reviveHero(game, game.player);

    expect(game.player).toMatchObject({ hp: game.player.maxHp, state: 'getup' });
    expect(game.player.invincible).toBeGreaterThan(0);
  });
});

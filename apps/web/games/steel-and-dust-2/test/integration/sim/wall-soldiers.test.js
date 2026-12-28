import { describe, expect, it } from 'vitest';
import { WALL_SOLDIERS } from '../../../src/data/enemies/types/wall-soldiers.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createWallGame } from '../../support/wall-game.js';
import { runTicks } from '../../support/test-game.js';

const LIGHT = { damage: 4, hitstop: 4, hitstun: 14, knockback: [1, 0] };

function faced(kind) {
  const { game } = createWallGame();
  const { player } = game;
  const soldier = spawnRaiderAt(game, kind, { x: player.x + 30, y: player.y });

  // whether a light blow from the front costs him anything as he stands
  const strike = () => {
    Object.assign(soldier, { state: 'idle', move: null, facing: -1, x: player.x + 30, vx: 0 });
    const before = soldier.hp;
    applyHit(game, { attacker: player, target: soldier, move: LIGHT, x: soldier.x, y: soldier.y });

    return before - soldier.hp;
  };

  return { game, soldier, strike };
}

function restDownTo(game, soldier, ticks) {
  for (let i = 0; i < 400 && soldier.shieldRest > ticks; i++) {
    game.player.hp = game.player.maxHp;
    runTicks(game, 1);
  }
}

describe("the Wall Spearman's round shield", () => {
  it('turns one light blow, is down for its rest, and turns one again after it', () => {
    const { game, soldier, strike } = faced('stonespear');

    expect(strike()).toBe(0);
    expect(soldier.shieldRest).toBe(WALL_SOLDIERS.stonespear.shieldRest);
    expect(strike()).toBe(LIGHT.damage);

    restDownTo(game, soldier, 1);
    expect(strike()).toBe(LIGHT.damage);

    restDownTo(game, soldier, 0);
    expect(strike()).toBe(0);
  });
});

describe('a blow on a Wall Spearman', () => {
  const broken = (game) => game.floaters.filter(({ text }) => text === 'guard break!').length;

  it('breaks no guard while his shield is down', () => {
    const { game, strike } = faced('stonespear');
    strike();
    expect(strike()).toBe(LIGHT.damage);
    expect(broken(game)).toBe(0);
  });

  it('is the end of him with no burst of gold, as he only goes home', () => {
    const ringsAfter = (kind) => {
      const { game, soldier } = faced(kind);
      knockOut(game, soldier, 1);

      return game.effects.filter(({ big }) => big).length;
    };

    expect(ringsAfter('knife')).toBe(1);
    expect(ringsAfter('stonespear')).toBe(0);
  });
});

describe("the Wall Shieldman's great shield", () => {
  it('turns every light blow, one after the other', () => {
    const { strike } = faced('stoneshield');

    expect([strike(), strike(), strike()]).toEqual([0, 0, 0]);
  });
});

import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { QUARRY_RAIDERS } from '../../../src/data/enemies/types/quarry-raiders.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const { sawyer, crater } = QUARRY_RAIDERS;
const LIGHT = { damage: 4, hitstop: 4, hitstun: 14, knockback: [1, 0] };

function faced(kind, distance) {
  const game = createPlayingGame();
  const { player } = game;
  Object.assign(player, { x: 200, invincible: 0, facing: 1 });
  const raider = spawnRaiderAt(game, kind, { x: 200 + distance, y: player.y });
  Object.assign(raider, { facing: -1, state: 'idle', airborne: false, invincible: 0 });

  return { game, player, raider };
}

function cost(kind, moveId, distance) {
  const { game, player, raider } = faced(kind, distance);
  if (moveId.startsWith('bare')) {
    raider.def = { ...raider.def, ...raider.def.bare };
  }

  startMove(game, raider, moveId);
  const before = player.hp;
  runTicks(game, moveLength(ENEMY_MOVES[moveId]));

  return before - player.hp;
}

function strike({ game, player, raider }, move = LIGHT) {
  game.tickCount += 30;
  Object.assign(raider, { state: 'idle', move: null, hitstop: 0 });

  return applyHit(game, { attacker: player, target: raider, move, x: raider.x, y: raider.y - 20 });
}

describe("the Stone Sawyer's blows", () => {
  it('reach a hero from as far off as he strikes', () => {
    expect(cost('sawyer', 'sawJab', sawyer.range + 4)).toBe(ENEMY_MOVES.sawJab.damage);
    expect(cost('sawyer', 'sawSweep', sawyer.range + 4)).toBe(ENEMY_MOVES.sawSweep.damage);
    expect(cost('sawyer', 'sawLunge', 60)).toBe(ENEMY_MOVES.sawLunge.damage);
  });

  it('sweep under a hero who has jumped', () => {
    const { game, player, raider } = faced('sawyer', 24);
    startMove(game, raider, 'sawSweep');
    runTicks(game, 28);
    Object.assign(player, { y: player.y - 30, vy: -3, airborne: true, state: 'air' });
    const before = player.hp;
    runTicks(game, 10);

    expect(player.hp).toBe(before);
  });
});

describe('the Crate Bearer', () => {
  it('reaches a hero with his hook, his crate, his sack and his bare hands', () => {
    expect(cost('crater', 'hookStrike', crater.range + 4)).toBe(ENEMY_MOVES.hookStrike.damage);
    expect(cost('crater', 'cratePush', crater.range + 4)).toBe(ENEMY_MOVES.cratePush.damage);
    expect(cost('crater', 'barePunch', crater.bare.range + 4)).toBe(ENEMY_MOVES.barePunch.damage);
    expect(cost('crater', 'bareShove', crater.bare.range + 4)).toBe(ENEMY_MOVES.bareShove.damage);
  });

  it('throws a sack of stone in an arc onto the hero', () => {
    const { game, player, raider } = faced('crater', 64);
    startMove(game, raider, 'stoneToss');
    const before = player.hp;
    runTicks(game, ENEMY_MOVES.stoneToss.startup + 4);
    expect(game.projectiles.map((shot) => shot.kind)).toContain('stoneSack');

    runTicks(game, 90);

    expect(before - player.hp).toBe(8);
    expect(game.projectiles.map((shot) => shot.kind)).not.toContain('stoneSack');
  });

  it('cracks, splits and then breaks his crate under three blows from the front', () => {
    const fight = faced('crater', 30);
    const { raider } = fight;
    const full = raider.hp;

    strike(fight);
    expect(raider.def.sprite).toBe('craterCracked');
    strike(fight);
    expect(raider.def.sprite).toBe('craterSplit');
    expect(raider.hp).toBe(full);

    strike(fight);

    expect(raider.def).toMatchObject({ sprite: 'craterBare', shield: false, speed: 0.9 });
    expect(raider.move.id).toBe('crateReel');
    expect(raider.hp).toBe(full);

    strike(fight);
    expect(raider.hp).toBe(full - LIGHT.damage);
  });

  it('counts no blow from behind, and one swing only once', () => {
    const fight = faced('crater', 30);
    const { game, player, raider } = fight;

    raider.facing = 1;
    strike(fight);
    expect(raider.crateBlows).toBeUndefined();

    raider.facing = -1;
    strike(fight);
    Object.assign(raider, { state: 'idle', hitstop: 0 });
    applyHit(game, { attacker: player, target: raider, move: LIGHT, x: raider.x, y: raider.y });

    expect(raider.crateBlows).toBe(1);
  });

  it('leaves the other Crate Bearers their crates', () => {
    const fight = faced('crater', 30);
    [1, 2, 3].forEach(() => strike(fight));
    const next = spawnRaiderAt(fight.game, 'crater', { x: 300, y: fight.player.y });

    expect(next.def.sprite).toBe('crater');
    expect(next.def.shield).toBe(true);
  });
});

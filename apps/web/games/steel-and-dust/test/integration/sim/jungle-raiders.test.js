import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { DROP } from '../../../src/data/ambush.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { enemySpriteFrame } from '../../../src/sim/enemy-animation.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnPiece } from '../../../src/sim/items/loot-pieces.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

function arenaWith(kind, { hero = 160, at = 220 } = {}) {
  const game = createPlayingGame();
  game.arena = { left: 0, right: 384 };
  game.player.x = hero;
  game.player.invincible = 99999;
  spawnEnemy(game, kind, 1);
  const enemy = game.fighters.find((fighter) => fighter.side === 'enemy');
  Object.assign(enemy, { entering: false, x: at, facing: -1 });

  return { game, enemy };
}

function coinAt(game, x) {
  spawnPiece(game, { kind: 'coin', x, y: game.player.y, vx: 0, vy: 0 });
  const coin = game.loot.at(-1);
  Object.assign(coin, { landed: true, time: 60 });

  return coin;
}

describe("Phnom Kulen's raiders", () => {
  beforeEach(() => {
    Math.random = seededRandom(3);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('heaves a rock from afar that comes down on the hero and breaks into shards', () => {
    const { game, enemy } = arenaWith('roller', { at: 270 });
    startMove(game, enemy, 'heave');
    runTicks(game, 41);
    const rock = game.projectiles.find((shot) => shot.kind === 'boulder');
    expect(rock.size).toBeCloseTo(0.55);
    for (let i = 0; i < 200 && !rock.dead; i++) {
      runTicks(game, 1);
    }

    expect(Math.abs(rock.x - 160)).toBeLessThan(24);
    expect(game.projectiles.filter((shot) => shot.kind === 'shard')).toHaveLength(2);
  });

  it('sends its monkey for a coin on the road, which runs off the screen with it', () => {
    const { game, enemy } = arenaWith('macaque', { hero: 60, at: 260 });
    const coin = coinAt(game, 200);
    let carried = false;
    for (let i = 0; i < 600 && !enemy.removed; i++) {
      runTicks(game, 1);
      carried ||= coin.carrier === enemy;
    }

    expect(carried).toBe(true);
    expect(enemy.removed).toBe(true);
    expect(game.loot).not.toContain(coin);
  });

  it('lets the coin go when a blow lands on the monkey', () => {
    const { game, enemy } = arenaWith('macaque', { hero: 60, at: 260 });
    const coin = coinAt(game, 250);
    for (let i = 0; i < 200 && coin.carrier !== enemy; i++) {
      runTicks(game, 1);
    }

    expect(coin.carrier).toBe(enemy);
    // the last raider down slows the world, so it takes a few ticks to see the coin fall
    knockOut(game, enemy, 1);
    runTicks(game, 4);
    expect(coin.carrier).toBeNull();
    expect(game.loot).toContain(coin);
  });

  it('fights the hero when no loot lies on the road', () => {
    const { game, enemy } = arenaWith('macaque', { hero: 160, at: 200 });
    const moves = new Set();
    for (let i = 0; i < 900; i++) {
      runTicks(game, 1);
      moves.add(enemy.move?.id);
    }

    expect(moves.has('claw')).toBe(true);
  });

  it('drops the Vine Raider in out of the trees on its rope, wherever its wave comes', () => {
    const game = createPlayingGame();
    game.arena = { left: 0, right: 384 };
    game.player.x = 160;
    game.stage.spawnQueue.push({ kind: 'vineman', side: 1, delay: 1, slot: 0 });
    runTicks(game, 2);
    expect(game.projectiles.some((shot) => shot.kind === 'dropMark')).toBe(true);
    runTicks(game, DROP.warn);
    const raider = game.fighters.find((fighter) => fighter.kind === 'vineman');
    expect(raider.dropping).toBe(true);
    expect(enemySpriteFrame(raider)[0]).toBe('rope');
    for (let i = 0; i < 120 && raider.dropping; i++) {
      runTicks(game, 1);
    }

    expect(raider.dropping).toBe(false);
    expect(raider.airborne).toBe(false);
  });
});

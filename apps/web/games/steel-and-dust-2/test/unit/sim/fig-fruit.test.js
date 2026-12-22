import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { thinkSlinger } from '../../../src/sim/brains/enemy/slinger.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { FIG } from '../../../src/sim/hazards/fig-fruit.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createTerrainGame } from '../../support/terrain-game.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const [LET_GO] = ENEMY_MOVES.figToss.figs;

function monkeyAt(distance, spec = {}, rise = 0) {
  const game = createTerrainGame({ length: 1200, ...spec });
  Object.assign(game, { arena: { left: 0, right: 384 }, crates: [] });
  Object.assign(game.stage, { spawnQueue: [], waveIndex: 0, waveDelay: -99999 });
  game.player.x = 150;
  const monkey = spawnRaiderAt(game, 'figMonkey', { x: 150 + distance, y: GROUND_Y - rise });
  monkey.ai.cooldown = 0;

  return { game, monkey };
}

const figsOf = (game) => game.projectiles.filter(({ kind }) => kind === 'figFruit');

describe('the Fig Monkey', () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('holds a fig up for more than half a second before it lets go', () => {
    const { game, monkey } = monkeyAt(90);
    startMove(game, monkey, 'figToss');
    runTicks(game, LET_GO - 1);

    expect(figsOf(game)).toHaveLength(0);

    runTicks(game, 2);

    expect(figsOf(game)).toHaveLength(1);
    expect(LET_GO).toBeGreaterThan(30);
  });

  it('stings a hero who stands still, and never knocks him down', () => {
    const { game, monkey } = monkeyAt(90);
    startMove(game, monkey, 'figToss');
    runTicks(game, 100);

    expect(game.player.maxHp - game.player.hp).toBeGreaterThan(0);
    expect(game.player.maxHp - game.player.hp).toBeLessThanOrEqual(FIG.damage);
    expect(game.player.state).not.toBe('down');
  });

  it('misses a hero who steps out from under it, and the fig bursts on the ground', () => {
    const { game, monkey } = monkeyAt(90);
    startMove(game, monkey, 'figToss');
    runTicks(game, LET_GO + 2);
    game.player.x = 40;
    const bursts = new Set();
    for (let i = 0; i < 60; i++) {
      runTicks(game, 1);
      game.summons.forEach((one) => one.sprite === 'figPulp' && bursts.add(one));
    }

    expect(game.player.hp).toBe(game.player.maxHp);
    expect(bursts.size).toBe(1);
  });

  it('throws down off the slab its figs are heaped on, and leaves loot to its kin', () => {
    const slab = { platforms: [{ at: 230, width: 48, rise: 104, kind: 'log' }] };
    const { game, monkey } = monkeyAt(100, slab, 104);
    monkey.hasToken = true;
    thinkSlinger(game, monkey, { distance: 100, playerDown: false });

    expect(monkey.move?.id).toBe('figToss');
    expect(ENEMY_TYPES.figMonkey.thief).toBe(false);
  });
});

import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { layoutFallingBlocks } from '../../../src/data/missions/root-hazards-layout.js';
import { tryTug } from '../../../src/sim/brains/enemy/tug.js';
import { createFallingBlocks } from '../../../src/sim/hazards/falling-blocks.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createTerrainGame } from '../../support/terrain-game.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const LOOSE = { x: 150, trigger: Infinity, stays: false, ceiling: 60, floor: GROUND_Y };

function haulerNear(blocks) {
  const game = createTerrainGame({ length: 1200 });
  Object.assign(game, { arena: { left: 0, right: 384 }, crates: [] });
  Object.assign(game.stage, { spawnQueue: [], waveIndex: 0, waveDelay: -99999 });
  game.player.x = 150;
  game.fallingBlocks = createFallingBlocks(blocks);
  const hauler = spawnRaiderAt(game, 'hauler', { x: 250, y: GROUND_Y });
  Object.assign(hauler, { hasToken: true, facing: -1 });
  hauler.ai.cooldown = 0;

  return { game, hauler };
}

describe('brick hanging loose', () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('with no trigger of its own waits for a hook, however far the hero goes', () => {
    const zones = [{ left: 100 }];
    const terrain = createTerrainGame({ length: 1200 }).terrain;
    const [block] = layoutFallingBlocks([{ fallingBlocks: [{ at: 50 }] }], zones, terrain);

    expect(block).toMatchObject({ x: 150, trigger: Infinity });
  });

  it('is pulled down by a Rope Hauler on a hero who stops under it', () => {
    const { game, hauler } = haulerNear([LOOSE]);

    expect(tryTug(game, hauler, { playerDown: false })).toBe(true);
    expect(hauler.move.id).toBe('ropeTug');

    runTicks(game, 36);

    expect(game.projectiles[0]).toMatchObject({ kind: 'chainHook', state: 'up' });
    expect(game.fallingBlocks[0].state).toBe('hanging');

    runTicks(game, 38);

    expect(game.fallingBlocks[0].state).toBe('warning');

    runTicks(game, 90);

    expect(game.fallingBlocks[0].state).toBe('gone');
    expect(game.player.hp).toBeLessThan(game.player.maxHp);
    expect(game.projectiles.filter(({ kind }) => kind === 'chainHook')).toEqual([]);
  });

  it('is left alone when the hero is clear of it, or the hauler himself is not', () => {
    const { game, hauler } = haulerNear([LOOSE]);
    game.player.x = 200;

    expect(tryTug(game, hauler, { playerDown: false })).toBe(false);

    game.player.x = 150;
    hauler.x = 160;

    expect(tryTug(game, hauler, { playerDown: false })).toBe(false);
  });

  it('is left alone while it hangs behind the hauler', () => {
    const { game, hauler } = haulerNear([LOOSE]);
    game.player.x = 122;
    Object.assign(hauler, { x: 123, facing: -1 });

    expect(tryTug(game, hauler, { playerDown: false })).toBe(false);
  });

  it('drops his hook and stays up when a blow stops him first', () => {
    const { game, hauler } = haulerNear([LOOSE]);
    tryTug(game, hauler, { playerDown: false });
    runTicks(game, 36);
    Object.assign(hauler, { state: 'hurt', move: null, stateTime: 20, hasToken: false });
    hauler.ai.cooldown = 99;
    runTicks(game, 60);

    expect(game.projectiles.filter(({ kind }) => kind === 'chainHook')).toEqual([]);
    expect(game.fallingBlocks[0].state).toBe('hanging');
  });
});

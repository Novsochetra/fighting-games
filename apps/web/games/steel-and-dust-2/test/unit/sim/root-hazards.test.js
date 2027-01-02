import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../src/art/fx-colors.js';
import { FALLING_BLOCK } from '../../../src/data/falling-blocks.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { createFallingBlocks } from '../../../src/sim/hazards/falling-blocks.js';
import { createRootStrikes, updateRootStrikes } from '../../../src/sim/hazards/root-strikes.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { blockGame, runBlocks } from '../../support/block-game.js';
import { createTerrainGame } from '../../support/terrain-game.js';

describe('a block the roots let go', () => {
  it('hangs until the lead hero passes its trigger, warns, falls and stays as a step', () => {
    const game = blockGame(true);
    runBlocks(game, 30);

    expect(game.fallingBlocks[0].state).toBe('hanging');

    game.player.x = 210;
    runBlocks(game, FALLING_BLOCK.warnStays);

    expect(game.fallingBlocks[0].state).toBe('warning');

    runBlocks(game, 60);

    expect(game.fallingBlocks[0].state).toBe('landed');
    expect(game.terrain.platforms.at(-1)).toMatchObject({ x: 284, y: 152, width: 32 });
  });

  it('hangs down into view by its own length, a dripstone, and falls from there', () => {
    const game = blockGame(false);
    game.fallingBlocks = createFallingBlocks([
      { x: 300, trigger: 200, stays: false, hang: 48, ceiling: 40, floor: 184 },
    ]);

    expect(game.fallingBlocks[0].y).toBe(88);

    game.player.x = 210;
    runBlocks(game, FALLING_BLOCK.warn + 2);

    expect(game.fallingBlocks[0].y).toBeGreaterThan(88);
    expect(game.fallingBlocks[0].y).toBeLessThan(100);
  });

  it('gives the warning it has of its own, with a crack', () => {
    const game = blockGame(false);
    const heard = [];
    game.io.sfx = (key) => heard.push(key);
    game.fallingBlocks[0].warn = 60;
    game.player.x = 210;

    runBlocks(game, 60);

    expect(game.fallingBlocks[0].state).toBe('warning');
    expect(heard).toEqual(['stoneCrack']);

    runBlocks(game, 1);

    expect(game.fallingBlocks[0].state).toBe('falling');
  });

  it('leaves a step of its own size where it has one', () => {
    const game = blockGame(true);
    game.fallingBlocks[0].size = [24, 20];
    game.player.x = 210;

    runBlocks(game, FALLING_BLOCK.warnStays + 60);

    expect(game.terrain.platforms.at(-1)).toMatchObject({ x: 288, y: 164, width: 24 });
  });

  it("lands in a root's earth, or in the dust its road has of its own", () => {
    const dustOf = (dust) => {
      const game = blockGame(true);
      Object.assign(game.fallingBlocks[0], { dust });
      game.player.x = 210;
      runBlocks(game, FALLING_BLOCK.warnStays + 60);

      return new Set(game.particles.map(({ color }) => color));
    };

    expect(dustOf()).toEqual(new Set([FX_COLORS.rootDust]));
    expect(dustOf('lateriteDust')).toEqual(new Set([FX_COLORS.lateriteDust]));
  });

  it('strikes the hero under it, and one that shatters leaves nothing behind', () => {
    const game = blockGame(false);
    game.player.x = 300;
    const hp = game.player.hp;

    runBlocks(game, FALLING_BLOCK.warn + 60);

    expect(game.fallingBlocks[0].state).toBe('gone');
    expect(game.player.hp).toBeLessThan(hp);
    expect(game.terrain.platforms).toHaveLength(0);
  });
});

describe('roots that strike through the road', () => {
  it('burst only while the zone fights its last wave, every so often', () => {
    const game = createTerrainGame({ ground: [[0, 0]] });
    game.rootStrikes = createRootStrikes([
      { x: 300, every: 100, first: 20, zone: 0, lastWave: 2, glow: 'amber' },
    ]);
    Object.assign(game.stage, { zoneIndex: 0, waveIndex: 1 });
    game.arena = { left: 0, right: 384 };
    game.fighters.push({ ...game.player, side: 'enemy', state: 'idle' });

    for (let i = 0; i < 50; i++) {
      updateRootStrikes(game);
    }

    expect(game.projectiles.filter((shot) => shot.kind === 'figRoot')).toHaveLength(0);

    game.stage.waveIndex = 2;
    for (let i = 0; i < 221; i++) {
      updateRootStrikes(game);
    }

    const roots = game.projectiles.filter((shot) => shot.kind === 'figRoot');

    expect(roots).toHaveLength(3);
    expect(roots[0]).toMatchObject({
      x: 300,
      y: groundAt(game.terrain, 300),
      marked: true,
      glow: 'amber',
    });
  });

  const rootsOf = (strike, { waveIndex, arena = null, boss = null }) => {
    const game = createTerrainGame({ ground: [[0, 0]] });
    const beat = { x: 300, every: 100, first: 20, zone: 0, lastWave: 2 };
    game.rootStrikes = createRootStrikes([{ ...beat, ...strike }]);
    Object.assign(game.stage, { zoneIndex: 0, waveIndex });
    Object.assign(game, { arena, boss });
    game.fighters.push({ ...game.player, side: 'enemy', state: 'idle' });
    for (let i = 0; i < 50; i++) {
      updateRootStrikes(game);
    }

    return game.projectiles.filter((shot) => shot.kind === 'figRoot').length;
  };

  it('burst in the wave they name instead, though the camera is not locked on it', () => {
    expect(rootsOf({ wave: 0 }, { waveIndex: 0 })).toBe(1);
    expect(rootsOf({ wave: 0 }, { waveIndex: 2, arena: { left: 0, right: 384 } })).toBe(0);
    expect(rootsOf({}, { waveIndex: 0 })).toBe(0);
  });

  it('wait for the boss to turn when they say so', () => {
    const fighting = { waveIndex: 2, arena: { left: 0, right: 384 } };
    const guardian = (hp) => ({ kind: 'guardian', hp, maxHp: 100 });

    expect(rootsOf({ turned: true }, { ...fighting, boss: guardian(90) })).toBe(0);
    expect(rootsOf({ turned: true }, { ...fighting, boss: guardian(10) })).toBe(1);
    expect(rootsOf({ turned: true }, fighting)).toBe(0);
  });

  it("are drawn from the road's own strip when they name one, and the Bayon's when not", () => {
    const game = createTerrainGame({ ground: [[0, 0]] });
    const beat = { every: 100, first: 20, zone: 0, lastWave: 0 };
    game.rootStrikes = createRootStrikes([
      { ...beat, x: 200, sprite: 'spRootStrike' },
      { ...beat, x: 300 },
    ]);
    Object.assign(game.stage, { zoneIndex: 0, waveIndex: 0 });
    game.arena = { left: 0, right: 384 };
    game.fighters.push({ ...game.player, side: 'enemy', state: 'idle' });
    for (let i = 0; i < 25; i++) {
      updateRootStrikes(game);
    }

    const roots = game.projectiles.filter((shot) => shot.kind === 'figRoot');

    expect(roots.map((root) => root.sprite)).toEqual(['spRootStrike', undefined]);
    expect(FX_SPRITES.spRootStrike.frames).toBe(FX_SPRITES.figRoot.frames);
  });
});

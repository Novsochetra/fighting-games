import { describe, expect, it } from 'vitest';
import { FALLING_BLOCK } from '../../../src/data/falling-blocks.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import {
  createFallingBlocks,
  updateFallingBlocks,
} from '../../../src/sim/hazards/falling-blocks.js';
import { createRootStrikes, updateRootStrikes } from '../../../src/sim/hazards/root-strikes.js';
import {
  PROP_WARN,
  createTimberProps,
  knockProp,
  timberPropsIn,
  updateTimberProps,
} from '../../../src/sim/hazards/timber-props.js';
import { strikeLakeProps } from '../../../src/sim/hazards/lake-strikes.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { createTerrainGame } from '../../support/terrain-game.js';

function blockGame(stays) {
  const game = createTerrainGame({ ground: [[0, 0]] });
  game.terrain = { ...game.terrain, platforms: [...game.terrain.platforms] };
  game.fallingBlocks = createFallingBlocks([
    { x: 300, trigger: 200, stays, ceiling: 40, floor: 184 },
  ]);
  game.player.x = 100;

  return game;
}

function runBlocks(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateFallingBlocks(game);
  }
}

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

describe('a timber prop', () => {
  it('stands in the way of a blow, falls at one, and drops its block where it stood', () => {
    const game = blockGame(false);
    game.timberProps = createTimberProps([{ x: 400, floor: 184 }]);
    const swing = { x: 390, y: 150, width: 20, height: 20 };

    expect(timberPropsIn(game, swing)).toHaveLength(1);

    knockProp(game, game.timberProps[0]);

    expect(timberPropsIn(game, swing)).toHaveLength(0);
    expect(game.fallingBlocks.at(-1)).toMatchObject({ x: 400, state: 'falling', reach: 36 });
  });

  it('gives its block its own look, and crumbs and dust if it says so', () => {
    const game = { ...blockGame(false), fxSeed: 3 };
    game.fallingBlocks = [];
    game.timberProps = createTimberProps([{ x: 400, floor: 184, look: 'b', crumbs: true }]);

    knockProp(game, game.timberProps[0]);
    runBlocks(game, 60);

    const [block] = game.fallingBlocks;
    expect(block.look).toBe('b');
    expect(Number.isFinite(block.landedAt)).toBe(true);
    expect(game.particles.some(({ kind }) => kind === 'lump')).toBe(true);
  });

  it('leaves its block at rest on the road where it stood, and nothing to stand on', () => {
    const game = blockGame(false);
    game.fallingBlocks = [];
    game.timberProps = createTimberProps([{ x: 400, floor: 184 }]);

    knockProp(game, game.timberProps[0]);
    runBlocks(game, 60);

    expect(game.fallingBlocks).toEqual([expect.objectContaining({ state: 'rested', y: 184 })]);
    expect(game.terrain.platforms).toHaveLength(0);
  });

  it('leaves a block that stays as a step where it stood, its own size, held by no root', () => {
    const game = blockGame(false);
    game.fallingBlocks = [];
    game.timberProps = createTimberProps([
      { x: 400, floor: 184, stays: true, size: [28, 24] },
      { x: 500, floor: 184, stays: true },
    ]);

    game.timberProps.forEach((prop) => knockProp(game, prop));

    expect(game.fallingBlocks[0].y).toBe(144);

    runBlocks(game, 60);

    expect(game.fallingBlocks.map(({ state }) => state)).toEqual(['landed', 'landed']);
    expect(game.terrain.platforms).toEqual([
      { x: 386, y: 160, width: 28, kind: 'fallenBlock' },
      { x: 484, y: 152, width: 32, kind: 'fallenBlock' },
    ]);
  });

  it('is knocked out by a blow that lands on it', () => {
    const game = blockGame(false);
    game.timberProps = createTimberProps([{ x: 400, floor: 184 }]);
    const blocks = game.fallingBlocks.length;

    strikeLakeProps(
      game,
      { x: 390, y: 150, width: 20, height: 20 },
      { direction: 1, struck: new Set() },
    );

    expect(game.timberProps[0].state).not.toBe('standing');
    expect(game.fallingBlocks).toHaveLength(blocks + 1);
  });
});

describe('a timber prop that warns before its block comes down', () => {
  const warnedGame = (prop = {}) => {
    const sounds = [];
    const game = blockGame(false);
    game.io = { ...game.io, sfx: (key) => sounds.push(key) };
    game.fallingBlocks = [];
    game.timberProps = createTimberProps([{ x: 400, floor: 184, warns: true, ...prop }]);
    knockProp(game, game.timberProps[0]);

    return { game, sounds };
  };

  const runProps = (game, ticks) => {
    for (let i = 0; i < ticks; i++) {
      updateTimberProps(game);
      updateFallingBlocks(game);
    }
  };

  it('creaks and leans with its block still on it, then lets it go', () => {
    const { game, sounds } = warnedGame();
    runProps(game, PROP_WARN - 1);

    expect(game.timberProps[0].state).toBe('giving');
    expect(game.fallingBlocks).toEqual([]);
    expect(sounds).toEqual(['creak']);

    runProps(game, 1);

    expect(game.timberProps[0].state).toBe('fallen');
    expect(game.fallingBlocks).toEqual([expect.objectContaining({ x: 400, state: 'falling' })]);
    expect(sounds).toEqual(['creak', 'timber']);
  });

  it('takes no second blow while it gives', () => {
    const { game } = warnedGame();
    runProps(game, 5);

    expect(timberPropsIn(game, { x: 390, y: 150, width: 20, height: 20 })).toEqual([]);
  });

  it('gives a hero on foot the time to walk out from under it', () => {
    const { game } = warnedGame({ stays: true, size: [40, 32] });
    game.player.x = 400;
    runProps(game, PROP_WARN);
    game.player.x = 400 + 20 + 16;
    runProps(game, 60);

    expect(game.fallingBlocks[0].state).toBe('landed');
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('strikes no wider than the block it holds, and still strikes who stays under it', () => {
    const { game } = warnedGame({ stays: true, size: [40, 32] });
    game.player.x = 400;
    runProps(game, PROP_WARN + 60);

    expect(game.fallingBlocks[0].reach).toBe(20);
    expect(game.player.hp).toBeLessThan(game.player.maxHp);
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
    const neakta = (hp) => ({ kind: 'neakta', hp, maxHp: 100 });

    expect(rootsOf({ turned: true }, { ...fighting, boss: neakta(90) })).toBe(0);
    expect(rootsOf({ turned: true }, { ...fighting, boss: neakta(10) })).toBe(1);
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

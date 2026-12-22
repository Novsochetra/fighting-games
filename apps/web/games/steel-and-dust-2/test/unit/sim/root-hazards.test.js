import { describe, expect, it } from 'vitest';
import { FALLING_BLOCK } from '../../../src/data/falling-blocks.js';
import {
  createFallingBlocks,
  updateFallingBlocks,
} from '../../../src/sim/hazards/falling-blocks.js';
import { createRootStrikes, updateRootStrikes } from '../../../src/sim/hazards/root-strikes.js';
import {
  createTimberProps,
  knockProp,
  timberPropsIn,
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

  it('leaves its block at rest on the road where it stood, and nothing to stand on', () => {
    const game = blockGame(false);
    game.fallingBlocks = [];
    game.timberProps = createTimberProps([{ x: 400, floor: 184 }]);

    knockProp(game, game.timberProps[0]);
    runBlocks(game, 60);

    expect(game.fallingBlocks).toEqual([expect.objectContaining({ state: 'rested', y: 184 })]);
    expect(game.terrain.platforms).toHaveLength(0);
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
});

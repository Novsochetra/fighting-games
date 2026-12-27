import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { updateFallingBlocks } from '../../../src/sim/hazards/falling-blocks.js';
import { strikeLakeProps } from '../../../src/sim/hazards/lake-strikes.js';
import {
  PROP_WARN,
  createTimberProps,
  knockProp,
  timberPropsIn,
  updateTimberProps,
} from '../../../src/sim/hazards/timber-props.js';
import { blockGame, runBlocks } from '../../support/block-game.js';

const PREAH_KHAN = MISSIONS.find((mission) => mission.theme === 'preahKhan');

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

  describe('that is a crane, its block hung out beside its post', () => {
    const CRANE = { x: 400, floor: 176, drop: 36, dropFloor: 200, rise: 22 };

    function craneGame(heroX) {
      const game = blockGame(false);
      game.fallingBlocks = [];
      game.timberProps = createTimberProps([CRANE]);
      Object.assign(game.player, { x: heroX, y: CRANE.floor });
      knockProp(game, game.timberProps[0]);

      return game;
    }

    it('lets it fall from where it hung onto the floor there', () => {
      const game = craneGame(100);

      expect(game.fallingBlocks[0]).toMatchObject({ x: 436, y: 154, floor: 200 });

      runBlocks(game, 60);

      expect(game.fallingBlocks[0]).toMatchObject({ state: 'rested', x: 436, y: 200 });
    });

    it('never strikes who struck its post from the far side, and strikes who stands under it', () => {
      const [atPost, under] = [396, 430].map((x) => {
        const game = craneGame(x);
        const { hp } = game.player;
        runBlocks(game, 60);

        return hp - game.player.hp;
      });

      expect(atPost).toBe(0);
      expect(under).toBeGreaterThan(0);
    });
  });

  it('lets its block splash into a pool, and raise dust anywhere else', () => {
    const { x, dropFloor } = { x: 5333, dropFloor: 200 };
    const heard = [dropFloor, 184].map((floor) => {
      const game = blockGame(false);
      const sounds = [];
      Object.assign(game, { missionIndex: MISSIONS.indexOf(PREAH_KHAN), fallingBlocks: [] });
      game.io = { ...game.io, sfx: (key) => sounds.push(key) };
      game.timberProps = createTimberProps([{ x: x - 37, floor: 176, drop: 37, dropFloor: floor }]);

      knockProp(game, game.timberProps[0]);
      runBlocks(game, 60);

      return sounds;
    });

    expect(heard).toEqual([
      ['timber', 'splash'],
      ['timber', 'break'],
    ]);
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

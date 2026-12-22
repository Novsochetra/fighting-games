import { describe, expect, it } from 'vitest';
import { FLOOD } from '../../../src/data/flood.js';
import { depthAt } from '../../../src/data/missions/floods.js';
import { blockWall } from '../../../src/sim/fighters/terrain-motion.js';
import { arenaBounds } from '../../../src/sim/fighters/arena-bounds.js';
import { updateFlood } from '../../../src/sim/hazards/flood.js';
import { floodLevelAt } from '../../../src/sim/stage/flood-level.js';
import { createFloodGame, floodedTerrain, rowAt } from '../../support/flood-game.js';
import { countRandomDraws, piece, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const inTheBreach = { x: 330, y: 200 };

describe('the ground under the flood', () => {
  it('is walked while it is shallow and stops feet where it is over their depth', () => {
    const terrain = floodedTerrain(6);
    const walker = { x: 301, y: 184, airborne: false, side: 'player' };
    expect(depthAt(terrain, 100, 184)).toBe(6);
    expect(blockWall(terrain, walker, { x: 299, y: 184 })).toBe(1);
    expect(blockWall(floodedTerrain(-8), { ...walker, x: 301 }, { x: 299, y: 184 })).toBe(0);
  });

  it('lets whoever stands out of his depth already walk out of it', () => {
    const terrain = floodedTerrain(30);
    const walker = { x: 120, y: 184, airborne: false, side: 'player' };
    expect(blockWall(terrain, walker, { x: 118, y: 184 })).toBe(0);
  });

  it("is read by others as a rise over the road's 0", () => {
    expect(floodLevelAt({ terrain: floodedTerrain(6) }, 100)).toBe(6);
    expect(floodLevelAt({ terrain: { platforms: [] } }, 100)).toBeNull();
    expect(floodLevelAt({}, 100)).toBeNull();
  });
});

describe('a wader', () => {
  it('goes at two thirds of his pace, and no slower in a dash', () => {
    const { game, hero } = createFloodGame(10);
    Object.assign(hero, { x: 100, y: 184, vx: 3, state: 'run' });
    updateFlood(game);
    expect(hero.x).toBeCloseTo(100 - 3 * (1 - FLOOD.wadePace));

    Object.assign(hero, { x: 100, state: 'dash' });
    updateFlood(game);
    expect(hero.x).toBe(100);
  });

  it('is slowed less at the ankles, and not at all in the air', () => {
    const { game, hero } = createFloodGame(3);
    Object.assign(hero, { x: 100, y: 184, vx: 2, state: 'run' });
    updateFlood(game);
    expect(hero.x).toBeCloseTo(100 - 2 * (1 - FLOOD.anklePace));

    Object.assign(hero, { x: 100, y: 183, airborne: true, state: 'air' });
    updateFlood(game);
    expect(hero.x).toBe(100);
  });

  it('is slowed the same if he is a raider', () => {
    const { game } = createFloodGame(10);
    const raider = Object.assign(spawnEnemy(game, 'grunt', 100), { y: 184, vx: -1, state: 'walk' });
    updateFlood(game);
    expect(raider.x).toBeCloseTo(100 + (1 - FLOOD.wadePace));
  });

  it('splashes as he steps in and leaves rings behind him as he goes', () => {
    const { game, sounds, flood, hero } = createFloodGame(10);
    Object.assign(hero, { x: 100, y: 184, vx: 3, state: 'run', animTime: 0 });
    updateFlood(game);
    updateFlood(game);
    expect(soundKeys(sounds)).toEqual(['splash']);
    expect(flood.stirs.map(({ kind }) => kind)).toEqual(['splash', 'ring', 'ring']);

    hero.vx = 0;
    for (let i = 0; i < FLOOD.ringTicks; i++) {
      updateFlood(game);
    }

    expect(flood.stirs).toEqual([]);
  });
});

describe('a body out of its depth', () => {
  it('is the hero, carried on to the nearest shore, hurt but never knocked out', () => {
    const { game, flood, hero } = createFloodGame(6);
    Object.assign(hero, { ...inTheBreach, airborne: true, state: 'air', hp: 4 });
    updateFlood(game);
    expect(hero).toMatchObject({ y: 168, airborne: false, state: 'idle', hp: 1 });
    expect(hero.x).toBeGreaterThan(364);
    expect(flood.stirs).toEqual([{ kind: 'splash', x: 330, time: 0 }, expect.anything()]);
  });

  it('is a raider, out at once with a bonus and his purse on the shore', () => {
    const { game } = createFloodGame(6);
    const raider = Object.assign(spawnEnemy(game, 'juggernaut', 330), inTheBreach);
    updateFlood(game);
    expect(raider.state).toBe('ko');
    expect(game.floaters.map(({ text }) => text)).toContain(FLOOD.ringOutText);
    expect(game.loot.every(({ y }) => y <= 184)).toBe(true);
  });

  it('is never a boss, nor a body out for good that lies where it is', () => {
    const { game } = createFloodGame(30);
    const boss = Object.assign(spawnEnemy(game, 'pheh', 330), inTheBreach);
    const fallen = Object.assign(spawnEnemy(game, 'grunt', 200), { y: 184, state: 'ko' });
    updateFlood(game);
    expect(boss.state).not.toBe('ko');
    expect(fallen).toMatchObject({ x: 200, y: 184 });
    expect(fallen.sinksTo).toBeUndefined();
  });
});

describe('a raider whose way in is drowned', () => {
  it('swims it, his head over the water, and is in the fight at the first footing', () => {
    const { game } = createFloodGame(30);
    const raider = Object.assign(spawnEnemy(game, 'grunt', 120), { y: 184, entering: true });
    updateFlood(game);
    expect(raider).toMatchObject({ swims: true, y: rowAt(30) + FLOOD.swimDepth });
    arenaBounds(game, raider);
    expect(raider.entering).toBe(true);

    Object.assign(raider, { x: 400, y: 168 });
    game.terrain.floods[0].level = rowAt(20);
    updateFlood(game);
    expect(raider).toMatchObject({ swims: false, y: 168 });
    arenaBounds(game, raider);
    expect(raider.entering).toBe(false);
  });
});

describe('what else the flood does', () => {
  it('floats loot on its surface', () => {
    const { game, flood } = createFloodGame(6);
    game.loot = [piece({ x: 330, y: 200, vy: 2 })];
    updateFlood(game);
    expect(game.loot[0].y).toBe(Math.round(flood.level) + 2);
  });

  it('draws no random number', () => {
    const { game, hero } = createFloodGame(10);
    Object.assign(hero, { x: 100, y: 184, vx: 3, state: 'run' });
    expect(countRandomDraws(() => updateFlood(game))).toBe(0);
  });
});

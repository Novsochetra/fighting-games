import { describe, expect, it } from 'vitest';
import { addDust } from '../../../src/sim/fx/particles.js';
import { RING_TICKS, createWading, updateWading } from '../../../src/sim/hazards/wading.js';
import { waterRound } from '../../../src/sim/stage/waded-water.js';
import { createLootGame, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const WATER = { from: 200, to: 320, wade: 0.6, level: 196, foot: 201 };

function floodedGame(spans = [WATER]) {
  const { game, sounds } = createLootGame();
  game.camera.x = 60;
  game.wading = createWading(spans);
  Object.assign(game.player, { x: 250, y: 200, vx: 2, state: 'run', airborne: false });

  return { game, sounds, hero: game.player };
}

describe('the water round a fighter', () => {
  it('is where his feet are under its line: not on a deck over it, nor in the air', () => {
    const at = (place) => waterRound([WATER], { x: 250, y: 200, airborne: false, ...place });

    expect(at({})).toBe(WATER);
    expect(at({ y: 176 })).toBeNull();
    expect(at({ airborne: true })).toBeNull();
    expect(at({ x: 320 })).toBeNull();
  });
});

describe('wading', () => {
  it('holds back a walk or a run, but no dash, blow or jump', () => {
    const { game, hero } = floodedGame();
    updateWading(game);
    expect(hero.x).toBeCloseTo(250 - 2 * 0.4);

    for (const free of [{ state: 'dash' }, { state: 'attack' }, { airborne: true, state: 'air' }]) {
      Object.assign(hero, { x: 250, airborne: false }, free);
      updateWading(game);
      expect(hero.x, free.state).toBe(250);
    }
  });

  it('holds back raiders as well', () => {
    const { game } = floodedGame();
    const raider = spawnEnemy(game, 'grunt', 280);
    Object.assign(raider, { y: 200, vx: -1, state: 'walk' });
    updateWading(game);

    expect(raider.x).toBeCloseTo(280 + 0.4);
  });

  it('leaves one frozen in a hit where he is', () => {
    const { game, hero } = floodedGame();
    hero.hitstop = 4;
    updateWading(game);

    expect(hero.x).toBe(250);
  });

  it('splashes as he comes down in it, and spreads rings that die away', () => {
    const { game, hero, sounds } = floodedGame();
    Object.assign(hero, { airborne: true, y: 150, state: 'air' });
    updateWading(game);
    Object.assign(hero, { airborne: false, y: 200, vx: 0, state: 'down' });
    updateWading(game);

    expect(soundKeys(sounds)).toEqual(['wetLand']);
    expect(game.wading.rings).toHaveLength(1);
    expect(game.wading.rings[0]).toMatchObject({ x: 250, y: 196 });

    for (let i = 0; i < RING_TICKS; i++) {
      updateWading(game);
    }

    expect(game.wading.rings).toEqual([]);
  });

  it('raises no dust off the floor under the water', () => {
    const { game } = floodedGame();
    addDust(game, { x: 250, y: 200, count: 4 });
    expect(game.particles).toEqual([]);

    addDust(game, { x: 250, y: 180, count: 4 });
    expect(game.particles).toHaveLength(4);
  });

  it('touches nobody on a road whose shallows are only seen', () => {
    const { game, hero } = floodedGame([{ from: 200, to: 320 }]);
    updateWading(game);

    expect(hero.x).toBe(250);
    expect(hero).not.toHaveProperty('wading');
  });
});

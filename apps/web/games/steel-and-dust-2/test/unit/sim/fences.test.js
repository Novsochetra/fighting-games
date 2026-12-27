import { describe, expect, it } from 'vitest';
import { FENCE } from '../../../src/data/lake-hazards.js';
import { missionOf } from '../../../src/sim/stage/mission.js';
import { updateProjectiles } from '../../../src/sim/hazards/projectiles.js';
import { isDeflectable } from '../../../src/sim/hazards/shot-rules.js';
import {
  createFences,
  isBroken,
  strikeFence,
  updateFences,
} from '../../../src/sim/hazards/fences.js';
import { createLootGame, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const AT = 300;

function fencedGame() {
  const { game, sounds } = createLootGame();
  game.fences = createFences([{ x: AT, y: game.player.y }]);
  game.player.x = AT - 40;

  return { game, sounds, fence: game.fences[0] };
}

function strikeAndWait(game, fence) {
  strikeFence(game, fence);
  for (let i = 0; i < FENCE.cooldown; i++) {
    updateFences(game);
  }
}

describe('the stake fence', () => {
  it('holds the hero back on its side, on foot or in the air', () => {
    const { game } = fencedGame();
    updateFences(game);

    Object.assign(game.player, { x: AT + 20, airborne: true, y: game.player.y - 60 });
    updateFences(game);

    expect(game.player.x).toBe(AT - FENCE.halfWidth);
  });

  it('holds a raider back on the far side too', () => {
    const { game } = fencedGame();
    const raider = spawnEnemy(game, 'grunt', AT + 30);
    updateFences(game);

    raider.x = AT - 6;
    updateFences(game);

    expect(raider.x).toBe(AT + FENCE.halfWidth);
  });

  it('keeps a raider clear of its far side on a road whose stakes hold raiders off, until they are broken', () => {
    const { game, fence } = fencedGame();
    const mission = missionOf(game);
    mission.stakesHoldOff = 48;
    const [beyond, beside] = [AT + 60, AT - 20].map((x) => spawnEnemy(game, 'grunt', x));
    const walkOn = () => {
      Object.assign(beyond, { x: beyond.x - 20, state: 'walk' });
      updateFences(game);
    };

    walkOn();
    expect([beyond.x, beyond.state, beside.x]).toEqual([AT + 48, 'idle', AT - 20]);

    fence.hits = FENCE.hits;
    walkOn();
    expect([beyond.x, beyond.state]).toEqual([AT + 28, 'walk']);
    delete mission.stakesHoldOff;
  });

  it('keeps those on their way in behind one another, however high the ground beyond the screen', () => {
    const { game } = fencedGame();
    const mission = missionOf(game);
    const floor = game.player.y;
    Object.assign(mission, { stakesHoldOff: 48, raidersApart: 20 });
    const men = [AT + 48, AT + 80, AT + 80].map((x) => spawnEnemy(game, 'grunt', x));
    men.slice(1).forEach((man) => Object.assign(man, { entering: true, y: floor - 136 }));
    for (let i = 0; i < 80; i++) {
      men.slice(1).forEach((man) => (man.x -= 0.75));
      updateFences(game);
    }

    const [first, second, third] = men.map(({ x }) => x).sort((one, other) => one - other);
    delete mission.stakesHoldOff;
    delete mission.raidersApart;
    expect(second - first).toBeGreaterThan(30);
    expect(third - second).toBeGreaterThan(30);
  });

  it('lets a bolt by, but stops it with a knock on a road whose stakes are thick, until they are broken', () => {
    const { game, sounds, fence } = fencedGame();
    const mission = missionOf(game);
    const fire = () => {
      const at = { x: AT + 40, y: game.player.y - 20, direction: -1, side: 'enemy' };
      game.projectiles = [{ kind: 'bolt', ...at, time: 0, damage: 9, hitTargets: new Set() }];
      const { hp } = game.player;
      for (let i = 0; i < 20; i++) {
        updateProjectiles(game);
      }

      return hp - game.player.hp;
    };

    expect(fire()).toBe(9);
    Object.assign(game.player, { hp: game.player.maxHp, x: AT - 40, invincible: 0 });
    mission.stakesStopShots = true;
    expect(fire()).toBe(0);
    expect(soundKeys(sounds)).toContain('blunt');
    expect(fence.hits).toBe(0);

    fence.hits = FENCE.hits;
    expect(fire()).toBe(9);
    delete mission.stakesStopShots;
  });

  it('keeps a bolt it stopped standing in the wood a while, past striking back, or until it breaks', () => {
    const { game, fence } = fencedGame();
    const mission = missionOf(game);
    mission.stakesStopShots = true;
    const at = { x: AT + 40, y: game.player.y - 20, direction: -1, side: 'enemy' };
    const shoot = (ticks) => {
      game.projectiles = [{ kind: 'bolt', ...at, time: 0, damage: 9, hitTargets: new Set() }];
      for (let i = 0; i < ticks; i++) {
        updateProjectiles(game);
      }

      return game.projectiles[0];
    };

    const bolt = shoot(20);
    expect(Math.abs(bolt.x - AT)).toBeLessThan(FENCE.halfWidth + 34);
    expect(isDeflectable(bolt)).toBe(false);
    expect(shoot(90)).toBeUndefined();

    shoot(20);
    fence.hits = FENCE.hits;
    updateProjectiles(game);
    expect(game.projectiles).toHaveLength(0);
    delete mission.stakesStopShots;
  });

  it('gives a hero who stands at it no cover from a knife thrown at his back', () => {
    const { game } = fencedGame();
    const mission = missionOf(game);
    mission.stakesStopShots = true;
    Object.assign(game.player, { x: AT - FENCE.halfWidth, invincible: 0 });
    const at = { x: AT - 70, y: game.player.y - 20, direction: 1, side: 'enemy', speed: 3.1 };
    game.projectiles = [{ kind: 'knife', ...at, time: 0, damage: 6, hitTargets: new Set() }];
    for (let i = 0; i < 40; i++) {
      updateProjectiles(game);
    }

    delete mission.stakesStopShots;
    expect(game.player.maxHp - game.player.hp).toBe(6);
  });

  it('stops no shot fired away from it by a raider who stands at it', () => {
    const { game } = fencedGame();
    const mission = missionOf(game);
    mission.stakesStopShots = true;
    const at = { x: AT - 14, y: game.player.y - 20, direction: -1, side: 'enemy' };
    game.projectiles = [{ kind: 'bolt', ...at, time: 0, damage: 9, hitTargets: new Set() }];
    updateProjectiles(game);
    delete mission.stakesStopShots;

    expect(game.projectiles.every(({ dead }) => !dead)).toBe(true);
    expect(game.projectiles).toHaveLength(1);
  });

  it('breaks at the third blow, half broken before it, and lets everyone by', () => {
    const { game, sounds, fence } = fencedGame();
    updateFences(game);

    strikeAndWait(game, fence);
    strikeAndWait(game, fence);
    expect(isBroken(fence)).toBe(false);
    strikeAndWait(game, fence);

    expect(isBroken(fence)).toBe(true);
    expect(soundKeys(sounds)).toEqual(['blunt', 'blunt', 'break']);
    game.player.x = AT + 30;
    updateFences(game);
    expect(game.player.x).toBe(AT + 30);
  });

  it('keeps the look its road gave it', () => {
    const [gate, stakes] = createFences([
      { x: AT, y: 184, look: 'gate' },
      { x: AT, y: 184 },
    ]);

    expect(gate.look).toBe('gate');
    expect('look' in stakes).toBe(false);
  });

  it('sheds chips of its own timber when it is struck', () => {
    const chipsOf = (look) => {
      const { game, fence } = fencedGame();
      Object.assign(fence, { look });
      strikeFence(game, fence);

      return new Set(
        game.particles.filter(({ kind }) => kind === 'chunk').map(({ color }) => color),
      );
    };

    expect([...chipsOf('gate')].some((color) => chipsOf().has(color))).toBe(false);
  });

  it('counts blows a cooldown apart, so one long swing is one blow', () => {
    const { game, fence } = fencedGame();

    strikeFence(game, fence);
    strikeFence(game, fence);

    expect(fence.hits).toBe(1);
  });
});

import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { thinkMelee } from '../../../src/sim/brains/enemy/melee.js';
import { thinkSlinger } from '../../../src/sim/brains/enemy/slinger.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { lobAt } from '../../../src/sim/hazards/lobs.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createTerrainGame } from '../../support/terrain-game.js';
import { runTicks } from '../../support/test-game.js';

const ROAD_END = 1200;
const originalRandom = Math.random;

// a fight on a flat road, the hero in the middle of the screen and the raider `distance` ahead
function raiderAt(kind, distance, spec = {}) {
  const game = createTerrainGame({ length: ROAD_END, ...spec });
  Object.assign(game, { arena: { left: 0, right: 384 }, crates: [] });
  Object.assign(game.stage, { spawnQueue: [], waveIndex: 0, waveDelay: -99999 });
  game.player.x = 150;
  const raider = spawnRaiderAt(game, kind, { x: 150 + distance, y: GROUND_Y });
  raider.ai.cooldown = 0;

  return { game, raider, distance: Math.abs(distance) };
}

const think = ({ game, raider, distance }) =>
  thinkMelee(game, raider, { distance, playerDown: false });

const shotsOf = (game, kind) => game.projectiles.filter((shot) => shot.kind === kind);

describe("Sambor Prei Kuk's raiders", () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  describe('the Brick Hod', () => {
    it('throws three bricks one after another, each where the hero stands by then', () => {
      const { game, raider } = raiderAt('hodman', 110);
      startMove(game, raider, 'brickThrow');
      const thrown = new Set();
      for (let i = 0; i < 80; i++) {
        runTicks(game, 1);
        shotsOf(game, 'brick').forEach((brick) => thrown.add(brick));
      }

      expect(thrown.size).toBe(3);
      expect(game.player.hp).toBeLessThan(game.player.maxHp);
      expect(game.player.state).not.toBe('down');
    });

    it('breaks a brick that misses on the ground, in brick shards', () => {
      const { game, raider } = raiderAt('hodman', 110);
      startMove(game, raider, 'brickThrow');
      runTicks(game, 34);
      game.player.x = 20;
      runTicks(game, 60);

      expect(game.player.hp).toBe(game.player.maxHp);
      expect(ENEMY_MOVES.brickThrow.bricks).toHaveLength(3);
      expect(game.summons.some(({ sprite }) => sprite === 'brickShards')).toBe(true);
    });

    it('bursts a brick on the face of the bank it flies into, not up on the top', () => {
      const ground = [
        [100, 0],
        [100, 80],
        [130, 80],
        [130, 0],
      ];
      const { game, raider } = raiderAt('hodman', 40, { ground });
      game.player.x = 60;
      raider.facing = -1;
      startMove(game, raider, 'brickThrow');
      const bursts = new Set();
      for (let i = 0; i < 60; i++) {
        runTicks(game, 1);
        game.summons.forEach((one) => one.sprite === 'brickShards' && bursts.add(one));
      }

      expect(bursts.size).toBeGreaterThan(0);

      bursts.forEach(({ y }) => expect(y).toBeGreaterThan(GROUND_Y - 60));
    });

    it('reaches as far as he throws from', () => {
      const { game, raider } = raiderAt('hodman', 158);
      startMove(game, raider, 'brickThrow');
      runTicks(game, 90);

      expect(game.player.hp).toBeLessThan(game.player.maxHp);
    });

    it('throws at a hero far below his wall top, as a Knife Slinger up there does not', () => {
      const wall = { platforms: [{ at: 240, width: 60, rise: 96, kind: 'log' }] };
      const throwsAt = (kind) => {
        const { game, raider } = raiderAt(kind, 110, wall);
        Object.assign(raider, { y: GROUND_Y - 96, hasToken: true });
        thinkSlinger(game, raider, { distance: 110, playerDown: false });

        return raider.move?.id ?? null;
      };

      expect(throwsAt('hodman')).toBe('brickThrow');
      expect(throwsAt('sling')).toBeNull();
    });

    it('lobs a brick up to a hero on a wall top, and down to one below', () => {
      for (const drop of [-60, -20, 0, 40, 90]) {
        const { lift, flight } = lobAt(drop);
        expect(flight, `${drop}`).toBeGreaterThan(0);
        expect(-lift * flight + 0.1 * flight * flight).toBeCloseTo(drop);
      }
    });
  });

  describe('the Shore Man', () => {
    it('rams from further off than another raider lunges', () => {
      const fight = raiderAt('shorer', 100);
      fight.raider.hasToken = true;
      think(fight);

      expect(fight.raider.move.id).toBe('ram');

      const cutter = raiderAt('knife', 100);
      cutter.raider.hasToken = true;
      cutter.raider.def = { ...cutter.raider.def, lunge: true };
      think(cutter);

      expect(cutter.raider.state).not.toBe('attack');
    });

    it('waits his turn by a timber that holds something up, and comes once it is his', () => {
      const fight = raiderAt('shorer', 120);
      fight.game.timberProps = [
        { x: 300, floor: GROUND_Y, state: 'standing' },
        { x: 262, floor: GROUND_Y, state: 'fallen' },
      ];
      think(fight);

      // the prop is behind him, so he backs up to it, facing the hero
      expect(fight.raider).toMatchObject({ state: 'walk', walkDirection: -1 });

      fight.raider.x = 298;
      think(fight);

      expect(fight.raider.state).toBe('idle');

      fight.raider.hasToken = true;
      Math.random = () => 0.9;
      think(fight);

      expect(fight.raider).toMatchObject({ state: 'walk', walkDirection: 1 });
    });

    it('waits under a leaning tower by its shores still up', () => {
      const fight = raiderAt('shorer', 120);
      fight.game.topples = [
        {
          state: 'leaning',
          shores: [
            { x: 280, standing: false },
            { x: 240, standing: true },
          ],
        },
      ];
      think(fight);

      expect(fight.raider).toMatchObject({ state: 'walk', walkDirection: 1 });
    });
  });

  describe('the Rope Hauler', () => {
    it('walks in like the rest, and does not drop out of the trees', () => {
      expect(ENEMY_TYPES.hauler.dropsIn).toBe(false);
      expect(ENEMY_TYPES.vineman.dropsIn).toBe(true);
    });

    it('keeps further off than the rest while he waits his turn, from the start', () => {
      const { ai } = raiderAt('hauler', 130).raider;
      expect(ai.spacing).toBe(ENEMY_TYPES.hauler.spacing[0]);
    });

    it('drags a hero at a distance to him on his hook, and rakes him', () => {
      const fight = raiderAt('hauler', 130);
      fight.raider.hasToken = true;
      think(fight);

      expect(fight.raider.move.id).toBe('ropeHook');

      runTicks(fight.game, 40);

      expect(shotsOf(fight.game, 'chainHook')).toHaveLength(1);

      for (let i = 0; i < 120 && fight.raider.move?.id !== 'hookYank'; i++) {
        runTicks(fight.game, 1);
      }

      expect(fight.raider.move.id).toBe('hookYank');
      expect(Math.abs(fight.game.player.x - fight.raider.x)).toBeLessThan(30);

      runTicks(fight.game, 40);

      expect(fight.game.player.hp).toBeLessThan(fight.game.player.maxHp);
    });
  });
});

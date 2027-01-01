import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FULL, LEAP, RAKE, THREAD } from '../../../src/data/enemies/signal-tyrant-beats.js';
import { SIGNAL_TYRANT_MOVES } from '../../../src/data/enemies/moves/signal-tyrant-moves.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import {
  arena,
  duelWithSignalTyrant,
  heal,
  meetSignalTyrant,
  platform,
  playMove,
} from '../../support/signal-tyrant-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const lengthOf = (move) => moveLength(SIGNAL_TYRANT_MOVES[move]);
const DIG_FLOOR = 200;

const walk = (game, way, from, to) => (tick) => {
  if (tick === from) {
    press(game, way);
  }

  if (tick === to) {
    release(game, way);
  }
};

describe('the Signal Tyrant in his fight', () => {
  beforeEach(() => {
    Math.random = seededRandom(3);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('comes once the last raider is down, and no raider comes after him', () => {
    const game = meetSignalTyrant();
    expect(game.arena).toMatchObject({ left: arena, right: platform.right });
    runTicks(game, 1300);
    expect(game.fighters.filter(({ side }) => side === 'enemy')).toEqual([game.boss]);
  });

  it('cannot be hurt while he comes down in his light', () => {
    const game = meetSignalTyrant();
    const { boss, player } = game;
    stand(game, player, arena + 140);
    for (let i = 0; i < 150; i++) {
      (i % 8 ? release : press)(game, 'light');
      runTicks(game, 1);
      heal(game);
    }

    expect(boss.hp).toBe(boss.maxHp);
  });

  it.each([
    ['tyrantRake', { offset: 250, from: 120 }, { way: 'right', at: RAKE.lock, until: RAKE.over }],
    [
      'tyrantLeap',
      { offset: 250, from: 90 },
      { way: 'left', at: LEAP.lock - 10, until: LEAP.lands },
    ],
  ])(
    '%s hits who stands still, and misses who walks off its mark',
    (move, where, { way, at, until }) => {
      const still = duelWithSignalTyrant();
      expect(playMove(still, move, { ...where, ticks: lengthOf(move) })).toBeGreaterThan(0);

      const game = duelWithSignalTyrant();
      const steer = walk(game, way, at, until);
      const lost = playMove(game, move, { ...where, ticks: LEAP.lands + 2, steer });
      expect(lost).toBe(0);
    },
  );

  it('his low shot hits who stands in its way, and goes under who jumps as it comes', () => {
    const shot = { ticks: 80, offset: 330, from: 120 };
    expect(playMove(duelWithSignalTyrant(), 'tyrantShot', shot)).toBeGreaterThan(0);

    const game = duelWithSignalTyrant();
    const jumps = walk(game, 'jump', 56, 76);
    expect(playMove(game, 'tyrantShot', { ...shot, ticks: 100, steer: jumps })).toBe(0);
  });

  it('breaks off and lies open when the knot in his threads is struck', () => {
    const game = duelWithSignalTyrant();
    const { boss } = game;
    const strikes = (tick) => {
      (tick > THREAD.joins && tick % 8 === 0 ? press : release)(game, 'light');
    };
    const lost = playMove(game, 'tyrantThread', {
      ...{ ticks: THREAD.rings[0], offset: 200, from: 84, steer: strikes },
    });
    expect(lost).toBe(0);
    expect(boss.move.id).toBe('tyrantStruck');
    expect(boss.hp).toBeLessThanOrEqual(boss.maxHp - 30);
    expect(game.projectiles.filter(({ kind }) => kind !== 'tyrantKnot')).toEqual([]);
  });

  it('sends three rings from the keeper, who stands as he stood', () => {
    const game = duelWithSignalTyrant();
    const from = new Set();
    playMove(game, 'tyrantThread', {
      ...{ ticks: THREAD.over, offset: 350, from: 84 },

      steer: () =>
        game.projectiles
          .filter(({ kind, time }) => kind === 'tyrantWave' && time === 1)
          .forEach((wave) => from.add(wave)),
    });
    expect(from.size).toBe(6);
  });

  it('loses his feet where he leaps onto the slab over his own ship', () => {
    const game = duelWithSignalTyrant();
    playMove(game, 'tyrantLeap', { ticks: LEAP.lands + 6, offset: 150, from: 300 });
    expect(game.boss.move.id).toBe('tyrantSlips');
    expect(game.boss.duel.slab.time).toBeGreaterThan(0);
  });

  it('leaves one place free in each row of his last move, in reach of the hero', () => {
    const game = duelWithSignalTyrant();
    const gaps = [];
    playMove(game, 'tyrantFullSignal', {
      ticks: FULL.over,

      steer: () => {
        const { gap } = game.boss.duel.acts?.[0] ?? {};
        if (gap !== undefined && gap !== gaps[gaps.length - 1]) {
          gaps.push(gap);
        }
      },
    });
    expect(gaps).toHaveLength(FULL.volleys.length);
  });

  it('has a ship that fills the dig with light when someone hides there too long', () => {
    const game = duelWithSignalTyrant();
    const { player } = game;
    const floods = [];
    for (let i = 0; i < 320; i++) {
      Object.assign(player, { x: arena + 40, y: DIG_FLOOR, airborne: false, vy: 0 });
      runTicks(game, 1);
      floods.push(game.projectiles.some(({ kind }) => kind === 'tyrantFlood'));
      heal(game);
    }

    expect(groundAt(game.terrain, arena + 40)).toBe(DIG_FLOOR);
    expect(floods.indexOf(true)).toBeGreaterThan(200);
    expect(floods).toContain(true);
  });
});

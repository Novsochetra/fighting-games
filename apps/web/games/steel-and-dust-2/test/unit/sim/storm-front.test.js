import { describe, expect, it } from 'vitest';
import {
  STORM_BACK,
  STORM_FALL,
  STORM_ROLL,
  callStorm,
  clearStorm,
  stormOver,
  stormTarget,
  updateStorm,
} from '../../../src/sim/bosses/storm-front.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createPlayingGame } from '../../support/test-game.js';

const boss = { kind: 'djinn', state: 'idle', hp: 100, maxHp: 100 };

function gameWith(own = {}) {
  const game = createPlayingGame();
  Object.assign(game, { arena: { left: 0, right: 384 }, boss: { ...boss }, ...own });

  return game;
}

function play(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.tickCount++;
    updateStorm(game);
  }
}

describe("a boss's storm front", () => {
  it('is nowhere until a move calls it, and costs a quiet road nothing', () => {
    const game = gameWith();
    play(game, 10);

    expect(game.storm).toBeNull();
    expect(stormOver(game, 5)).toBeNull();
  });

  it('rolls in over the ends a move asks for, stays, and draws back', () => {
    const game = gameWith();
    callStorm(game, game.boss, { storm: { ticks: 200, sides: ['right'] } });

    play(game, STORM_ROLL / 2);
    expect(game.storm.left).toBe(0);
    expect(game.storm.right).toBeCloseTo(48, 5);

    play(game, STORM_ROLL);
    expect(game.storm.right).toBe(96);
    expect([10, 200, 300].map((x) => stormOver(game, x))).toEqual([null, null, 'right']);

    play(game, 200 + STORM_BACK);
    expect(game.storm.right).toBe(0);
  });

  it('holds both ends of his own court, as wide as its zone says, once he is under half', () => {
    const zone = MISSIONS[0].zones[0];
    zone.storm = { left: 60, right: 120 };
    const game = gameWith();
    expect(stormTarget(game)).toEqual({ left: 0, right: 0 });

    game.boss.hp = 40;
    expect(stormTarget(game)).toEqual({ left: 60, right: 120 });
    delete zone.storm;
  });

  it('blows whoever stands in it gently back into the open, and nobody on the wing or still coming in', () => {
    const game = gameWith();
    callStorm(game, game.boss, { storm: { ticks: 900 } });
    play(game, STORM_ROLL + 1);
    const { player } = game;
    const others = [{ hover: 100 }, { entering: true }].map((more) => ({
      ...player,
      x: 360,
      ...more,
    }));
    game.fighters.push(...others);
    player.x = 360;
    play(game, 30);
    expect(player.x).toBeGreaterThan(320);
    expect(player.x).toBeLessThan(350);
    expect(others.map(({ x }) => x)).toEqual([360, 360]);

    play(game, 200);
    expect(player.x).toBeCloseTo(384 - 96 - 10, -1);
    expect(stormOver(game, player.x)).toBeNull();
    player.x = 20;
    play(game, 250);
    expect(stormOver(game, player.x)).toBeNull();
  });

  it('drops out of the air where it stands once he is beaten', () => {
    const game = gameWith();
    callStorm(game, game.boss, { storm: { ticks: 200 } });
    play(game, STORM_ROLL + 1);
    game.boss.state = 'ko';
    play(game, 1);

    expect(game.storm).toMatchObject({ left: 96, right: 96, fallen: 1 });
    expect(stormOver(game, 5)).toBeNull();

    play(game, STORM_FALL);
    expect(game.storm).toEqual({ left: 0, right: 0 });
  });

  it('is gone with a new run', () => {
    const game = gameWith();
    callStorm(game, game.boss, { storm: { ticks: 200 } });
    play(game, 5);
    clearStorm(game);

    expect(game).toMatchObject({ storm: null, stormCall: null, stormEyes: null, gale: null });
  });
});

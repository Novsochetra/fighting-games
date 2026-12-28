import { describe, expect, it } from 'vitest';

import { createMemory, drive, keepAlive } from '../../../../../dev/tour/src/autopilot/drive.js';
import { startPlay } from '../../../../../src/sim/stage/flow.js';
import { spawnRaiderAt } from '../../../../../src/sim/stage/spawn-enemy.js';
import { currentZone } from '../../../../../src/sim/stage/mission.js';
import { createScenarioGame } from '../../../../support/game-driver.js';
import { toppleGame } from '../../../../support/topple-game.js';

function withRaider() {
  const game = createScenarioGame('moss', 0);
  startPlay(game);
  game.fighters = game.fighters.filter((fighter) => fighter.side !== 'enemy');
  const raider = spawnRaiderAt(game, 'grunt', { x: game.player.x + 120, y: game.player.y });

  return { game, raider };
}

describe('the autopilot in a fight', () => {
  it('fights on while the raiders still lose health', () => {
    const { game, raider } = withRaider();

    drive(game, createMemory(), { quickFights: false });

    expect(raider.state).not.toBe('ko');
  });

  it('calls off a fight where no raider has lost health for a long time', () => {
    const { game, raider } = withRaider();
    const memory = { ...createMemory(), stall: 600, health: raider.hp };

    drive(game, memory, { quickFights: false });

    expect(raider.state).toBe('ko');
    expect(memory.stall).toBe(0);
  });

  it('ends each fight at once in quick mode', () => {
    const { game, raider } = withRaider();

    drive(game, createMemory(), { quickFights: true });

    expect(raider.state).toBe('ko');
  });
});

describe('the autopilot on a ride', () => {
  it('leaves the boss who waits at its end alone, though he is on the screen all the way', () => {
    const { game, raider } = withRaider();
    game.stage.exit = { phase: 'ride', time: 40, length: 400 };

    drive(game, createMemory(), { quickFights: true });

    expect(raider.state).not.toBe('ko');

    game.stage.exit = null;
    drive(game, createMemory(), { quickFights: true });

    expect(raider.state).toBe('ko');
  });
});

describe('the autopilot stuck on the road', () => {
  const STUCK = 301;

  function stuckAt(offset, changes = {}) {
    const { game, at, restore } = toppleGame({ topples: [] });
    Object.assign(game, changes);
    currentZone(game).exit = { x: at(500), width: 80 };
    game.player.x = at(offset);
    const memory = { ...createMemory(), bestX: at(offset), still: STUCK };
    const steppedFrom = drive(game, memory, { quickFights: true });
    restore();

    return { steppedFrom, x: at(offset), now: game.player.x };
  }

  it('is set down a step further on', () => {
    const { steppedFrom, x, now } = stuckAt(300);

    expect(steppedFrom).toBe(x);
    expect(now).toBeGreaterThan(x);
  });

  it('waits past the way down that ends a zone, for raiders he outran', () => {
    expect(stuckAt(600).steppedFrom).toBeNull();
  });

  it('is left to walk to the door by himself once the mission is won', () => {
    const { steppedFrom, x, now } = stuckAt(300, { clearTime: 1 });

    expect(steppedFrom).toBeNull();
    expect(now).toBe(x);
  });
});

describe('the autopilot keeping the hero alive', () => {
  it('fills the health of a standing hero and keeps 2 lives', () => {
    const { game } = withRaider();
    game.player.hp = 1;
    game.lives = 0;

    keepAlive(game);

    expect(game.player.hp).toBe(game.player.maxHp);
    expect(game.lives).toBe(2);
  });

  it('leaves a knocked-out hero and more lives as they are', () => {
    const { game } = withRaider();
    Object.assign(game.player, { hp: 0, state: 'ko' });
    game.lives = 5;

    keepAlive(game);

    expect(game.player.hp).toBe(0);
    expect(game.lives).toBe(5);
  });
});

import { describe, expect, it } from 'vitest';
import { ringMeets } from '../../../src/sim/bosses/hive-titan/ring-strike.js';
import { STONE_FLIES, hasBurst, spitStone } from '../../../src/sim/hazards/dusk-stones.js';
import { HIVE_TITAN_RULES } from '../../../src/sim/hazards/hive-titan-rules.js';
import { WAVE_LASTS, isRunning, releaseWaves } from '../../../src/sim/hazards/hive-titan-waves.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const FAR_AWAY = 100000;

function emptyRoad() {
  const game = createPlayingGame();
  game.stage.spawnQueue = [];
  game.fighters = [game.player];
  game.player.invincible = FAR_AWAY;

  return game;
}

describe('a wave of dust', () => {
  it('runs out to both sides of the blow, and is gone after a while', () => {
    const game = emptyRoad();
    const { x, y } = game.player;
    releaseWaves(game, { x, y });
    const [left, right] = game.projectiles;
    runTicks(game, 20);
    expect(left.x).toBeLessThan(x - 40);
    expect(right.x).toBeGreaterThan(x + 40);
    expect(isRunning(right)).toBe(true);
    runTicks(game, WAVE_LASTS);
    expect(game.projectiles).toHaveLength(0);
  });

  it('is low enough to jump', () => {
    const { height } = HIVE_TITAN_RULES.dustWave.area({ x: 0, y: 0 });
    expect(height).toBeLessThanOrEqual(14);
  });
});

describe('a stone of dusk', () => {
  it('flies high and comes down where it was aimed, when it was due', () => {
    const game = emptyRoad();
    const floor = game.player.y;
    const from = { x: game.player.x + 60, y: floor - 30 };
    spitStone(game, { from, to: from.x + 80, floor });
    const [stone] = game.projectiles;
    let top = stone.y;
    while (!hasBurst(stone)) {
      runTicks(game, 1);
      top = Math.min(top, stone.y);
      expect(stone.time).toBeLessThanOrEqual(STONE_FLIES);
    }

    expect(top).toBeLessThan(from.y - 40);
    expect(stone.x).toBe(from.x + 80);
    expect(stone.y).toBe(floor);
  });
});

describe('a ring that closes', () => {
  const ring = { x: 192, y: 132, was: 80, radius: 78, gap: 1 };
  const bodyAt = (x) => ({ x: x - 6, y: 120, width: 12, height: 32 });

  it('strikes who it goes over on its closed side', () => {
    expect(ringMeets(ring, bodyAt(192 - 79))).toBe(true);
  });

  it('goes by over who stands on its open side', () => {
    expect(ringMeets(ring, bodyAt(192 + 79))).toBe(false);
  });

  it('strikes nobody it has not reached, or has gone by', () => {
    expect(ringMeets(ring, bodyAt(192 - 40))).toBe(false);
    expect(ringMeets(ring, bodyAt(192 - 120))).toBe(false);
  });

  it('has no open side left in its very middle', () => {
    const closing = { ...ring, was: 10, radius: 8 };
    expect(ringMeets(closing, bodyAt(192 + 6))).toBe(true);
  });
});

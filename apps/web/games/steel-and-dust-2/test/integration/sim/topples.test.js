import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createMemory, drive, keepAlive } from '../../../dev/tour/src/autopilot/drive.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { createBot } from '../../support/bot.js';
import { createGameDriver } from '../../support/game-driver.js';
import { riseOf, startAt, step, walkTo } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks, tap } from '../../support/test-game.js';
import { TOWER, fellTopple, toppleGame } from '../../support/topple-game.js';

const originalRandom = Math.random;
const FAR = TOWER.at + TOWER.length;
let road = null;

beforeEach(() => {
  Math.random = seededRandom(22);
  road = toppleGame();
});

afterEach(() => {
  road.restore();
  Math.random = originalRandom;
});

function strikeUntil(game, isDone) {
  for (let i = 0; i < 40 && !isDone(); i++) {
    tap(game, 'light');
    step(game, 12);
  }
}

describe('a bridge the hero fells', () => {
  it('comes down by his own light blows, first one shore, then the other', () => {
    const { game, topple, at } = road;
    startAt(game, at(436));
    strikeUntil(game, () => topple.state !== 'standing');

    expect(topple.state).toBe('leaning');

    startAt(game, at(486));
    strikeUntil(game, () => topple.state !== 'leaning');
    step(game, 60);

    expect(topple.state).toBe('down');
  });

  it('is walked from rim to rim without a dip', () => {
    const { game, topple, at } = road;
    fellTopple(game, topple);
    startAt(game, at(TOWER.at - 40));

    for (const offset of [TOWER.at + 20, TOWER.at + 64, FAR - 8, FAR + 40]) {
      expect(riseOf(walkTo(game, at(offset)))).toBe(TOWER.top);
    }
  });

  it('never drops him through, and he leaves the bed under it on foot', () => {
    const { game, topple, at } = road;
    fellTopple(game, topple);
    startAt(game, at(TOWER.at + 60), { onDeck: true });
    game.input.held.down = true;
    tap(game, 'jump');
    step(game, 40);
    game.input.held.down = false;

    expect(riseOf(game.player)).toBe(TOWER.top);

    startAt(game, at(TOWER.at + 30));

    expect(
      riseOf(walkTo(game, at(FAR + 40), { jumps: [at(488), at(506), at(522), at(538)] })),
    ).toBe(TOWER.top);
  });

  it('is leapt up to by a raider in the bed, once the hero is on it', () => {
    const { game, topple, at } = road;
    fellTopple(game, topple);
    startAt(game, at(TOWER.at + 60), { onDeck: true });
    const raider = spawnRaiderAt(game, 'grunt', {
      x: at(TOWER.at + 50),
      y: groundAt(game.terrain, at(TOWER.at + 50)),
    });

    let highest = raider.y;
    for (let i = 0; i < 600; i++) {
      Object.assign(game.player, { x: at(TOWER.at + 60), hp: game.player.maxHp });
      runTicks(game, 1);
      highest = Math.min(highest, raider.y);
    }

    expect(highest).toBeLessThanOrEqual(topple.y);
  });

  it('is come down from by a raider left on it, once the hero is in the bed', () => {
    const { game, topple, at } = road;
    fellTopple(game, topple);
    startAt(game, at(TOWER.at + 60));
    const raider = spawnRaiderAt(game, 'grunt', { x: at(TOWER.at + 64), y: topple.y });
    for (let i = 0; i < 300; i++) {
      game.player.hp = game.player.maxHp;
      runTicks(game, 1);
    }

    expect(riseOf(raider)).toBeLessThan(TOWER.top);
  });
});

describe('those who play by themselves', () => {
  it('the tour goes for the shores, keeps clear, and is not stuck while it falls', () => {
    const { game, topple, at } = road;
    const memory = createMemory();
    startAt(game, at(300));
    const nudged = [];
    for (let i = 0; i < 3000 && game.player.x < at(FAR + 60); i++) {
      keepAlive(game);
      nudged.push(drive(game, memory, { quickFights: true }));
      tick(game);
    }

    expect(topple.state).toBe('down');
    expect(game.player.x).toBeGreaterThanOrEqual(at(FAR + 60));
    expect(nudged.filter((from) => from !== null)).toEqual([]);
  });

  it('the bot that records runs fells it too, with no raider about', () => {
    const { game, topple, at } = road;
    const driver = createGameDriver(game);
    const bot = createBot(driver, {});
    startAt(game, at(300));
    for (let i = 0; i < 3000 && topple.state !== 'down'; i++) {
      game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
      game.player.hp = game.player.maxHp;
      bot.step(i);
      driver.tick();
      driver.afterTick();
    }

    expect(topple.state).toBe('down');
  });
});

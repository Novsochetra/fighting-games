import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { CRIMSON_STORM } from '../../../src/data/ultimates/crimson-storm.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import {
  BITE_AT,
  CROSS_AT,
  HAUL_AT,
  HAULED_AT,
  STORM_BLOWS,
} from '../../../src/sim/ultimates/storm-timing.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;

function addRaider(game, { offset, kind = 'grunt', boss = false }) {
  spawnEnemy(game, kind, 1);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: game.player.x + offset, hp: 400, maxHp: 400 });
  raider.def = { ...raider.def, boss };
  raider.ai.cooldown = 999;

  return raider;
}

function ultimate(raiders) {
  const game = createPlayingGame({ settings: { hero: 'redstorm' } });
  runTicks(game, 30);
  game.player.x += 100;
  game.player.facing = 1;
  const added = raiders.map((raider) => addRaider(game, raider));
  game.ultMeter = 100;
  tap(game, 'ult');

  return { game, raiders: added };
}

const runTo = (game, time) => {
  while (game.player.state === 'ult' && game.player.stateTime < time) {
    runTicks(game, 1);
  }
};

const hurt = ({ hp, maxHp }) => maxHp - hp;

describe("the pull in Red Storm's ultimate", () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('drags everyone on the screen to his feet, and he stays where he stands', () => {
    const { game, raiders } = ultimate([{ offset: 50 }, { offset: 140 }, { offset: -80 }]);
    const stood = game.player.x;
    runTo(game, BITE_AT);
    expect(raiders.map(hurt)).toEqual(raiders.map(() => CRIMSON_STORM.bite.damage));

    runTo(game, HAULED_AT - 1);
    expect(game.player.x).toBe(stood);
    for (const { x } of raiders) {
      expect(x - stood).toBeGreaterThan(10);
      expect(x - stood).toBeLessThan(40);
    }
  });

  it('lands each blow on all of them, held together in front of him', () => {
    const { game, raiders } = ultimate([{ offset: 50 }, { offset: 140 }, { offset: -80 }]);
    runTo(game, CROSS_AT - 1);
    const { bite, blow } = CRIMSON_STORM;
    const dealt = bite.damage + STORM_BLOWS.length * blow.damage;
    expect(raiders.map(hurt)).toEqual(raiders.map(() => dealt));
  });

  it('brings a raider in the air down to his feet', () => {
    const { game, raiders } = ultimate([{ offset: 90 }]);
    runTo(game, BITE_AT - 1);
    Object.assign(raiders[0], { y: raiders[0].y - 40, vy: 0, airborne: true, state: 'juggle' });
    runTo(game, HAULED_AT - 1);
    expect(raiders[0].x - game.player.x).toBeLessThan(40);
    expect(game.player.y - raiders[0].y).toBeLessThan(6);
  });

  it('takes him to a boss, who is too big to drag, and brings the rest along', () => {
    const { game, raiders } = ultimate([
      { offset: -60 },
      { offset: 120, kind: 'juggernaut', boss: true },
    ]);
    runTo(game, HAUL_AT - 1);
    const [stood, bossStood] = [game.player.x, raiders[1].x];
    runTo(game, HAULED_AT - 1);
    expect(game.player.x - stood).toBeGreaterThan(50);
    expect(Math.abs(raiders[1].x - bossStood)).toBeLessThan(6);
    expect(Math.abs(raiders[0].x - game.player.x)).toBeLessThan(40);
  });

  it('draws the chain back in with nobody on it', () => {
    const { game } = ultimate([]);
    const stood = game.player.x;
    runTo(game, HAUL_AT);
    const frames = [];
    while (game.player.stateTime < HAULED_AT - 1) {
      frames.push(game.player.ultFrame.join(' '));
      runTicks(game, 1);
    }

    expect(frames[0]).toBe('hook_pull 9');
    expect(game.player.ultFrame).toEqual(['hook_pull', 13]);
    expect(game.player.x).toBe(stood);
  });
});

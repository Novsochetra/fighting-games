import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { heroAnimation } from '../../../src/sim/hero-animation.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;
const AT_HIS_FEET = 24;

function fight(offsets) {
  const game = createPlayingGame({ settings: { hero: 'redstorm' } });
  runTicks(game, 30);
  game.player.x += 60;
  game.player.facing = 1;
  game.ultMeter = 0;

  const raiders = offsets.map((offset) => {
    spawnEnemy(game, 'grunt', 1);
    const raider = game.fighters.at(-1);
    Object.assign(raider, { entering: false, x: game.player.x + offset, hp: 400, maxHp: 400 });
    raider.ai.cooldown = 999;

    return raider;
  });

  return { game, raiders };
}

function pullFromAfar(game) {
  game.input.held.down = true;
  tap(game, 'light');
  game.input.held.down = false;
}

const gaps = (game, raiders) => raiders.map(({ x }) => Math.round(x - game.player.x));

function runUntil(game, done) {
  for (let i = 0; i < 90 && !done(); i++) {
    runTicks(game, 1);
  }
}

describe('the pull of Red Storm that needs no power', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('brings everyone on the chain to his feet, standing and dazed, with an empty bar', () => {
    const { game, raiders } = fight([58, 72]);
    pullFromAfar(game);
    expect(game.player.move.id).toBe('DL');
    const power = game.ultMeter;
    runUntil(game, () => game.player.move?.reelsIn && game.player.moveTime >= 10);

    expect(Math.max(...gaps(game, raiders))).toBeLessThan(AT_HIS_FEET);
    for (const raider of raiders) {
      expect(raider).toMatchObject({ state: 'hurt', airborne: false });
      expect(raider.stateTime).toBeGreaterThan(12);
    }

    expect(game.ultMeter).toBeGreaterThanOrEqual(power);
  });

  it('leaves the next blow to the player: a slash straight after it lands', () => {
    const { game, raiders } = fight([66]);
    pullFromAfar(game);
    runUntil(game, () => game.player.move?.reelsIn && game.player.moveTime >= 8);

    const { hp } = raiders[0];
    tap(game, 'light');
    runUntil(game, () => game.player.move?.id === 'L1' && game.player.hitConfirmed);

    expect(raiders[0].hp).toBeLessThan(hp);
    expect(raiders[0].state).toBe('hurt');
  });

  it('is also the fourth slash of his string, and the launcher after it still lands', () => {
    const { game, raiders } = fight([22, 48]);
    const seen = new Set();
    for (let i = 0; i < 24 && game.player.move?.id !== 'L5'; i++) {
      tap(game, 'light');
      runTicks(game, 5);
      seen.add(game.player.move?.id);
    }

    expect([...seen]).toEqual(['L1', 'L2', 'L3', 'L4', 'L5']);
    runUntil(game, () => raiders.every(({ airborne }) => airborne));
    expect(raiders.map(({ airborne }) => airborne)).toEqual([true, true]);
  });

  it('throws from the frame where the hook leaves his hand, and draws it back in alone', () => {
    const { game } = fight([]);
    pullFromAfar(game);

    const frames = [];
    runUntil(game, () => {
      frames.push(heroAnimation(game.player));

      return game.player.state !== 'attack';
    });

    expect(frames[0]).toEqual(['hook_pull', 3]);
    expect(frames).toContainEqual(['hook_pull', 7]);
    expect(frames).toContainEqual(['hook_pull', 12]);
  });
});

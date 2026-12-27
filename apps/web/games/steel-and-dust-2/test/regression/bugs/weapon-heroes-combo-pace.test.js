import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;
const PRESS_EVERY = 6;
const STARTS_TO_SECOND_STRING = 6;

function fightWith(hero) {
  const game = createPlayingGame({ settings: { hero } });
  runTicks(game, 30);
  game.player.x += 60;
  game.player.facing = 1;

  spawnEnemy(game, 'grunt', 1);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: game.player.x + 22, hp: 4000, maxHp: 4000 });
  raider.ai.cooldown = 999;

  return game;
}

function lightStringStarts(hero) {
  const game = fightWith(hero);
  const starts = [];
  let last = null;
  for (let i = 0; i < 200 && starts.length < STARTS_TO_SECOND_STRING; i++) {
    if (i % PRESS_EVERY === 0) {
      tap(game, 'light');
    } else {
      runTicks(game, 1);
    }

    const id = game.player.move?.id;
    if (id && id !== last) {
      starts.push({ id, tick: i });
    }

    last = id;
  }

  return starts;
}

// both felt late and stuttering beside Break Spin: theirs took up to 45% longer
describe('the light strings of the heroes with long weapons', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(['redstorm', 'thundermaster', 'bluetiger', 'nightviper', 'blossomronin', 'angkor'])(
    'keep near the pace of Break Spin: %s',
    (hero) => {
      const quick = lightStringStarts('breakspin');
      const long = lightStringStarts(hero);
      expect(long.map(({ id }) => id)).toEqual(['L1', 'L2', 'L3', 'L4', 'L5', 'L1']);
      expect(long[1].tick - quick[1].tick).toBeLessThanOrEqual(2);
      expect(long[5].tick / quick[5].tick).toBeLessThan(1.2);
    },
  );
});

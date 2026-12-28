import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { heroAnimation } from '../../../src/sim/hero-animation.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, press, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const CHARGED = 20;

function fightBareHanded({ gap } = {}) {
  const game = createPlayingGame({ settings: { hero: 'bokator' } });
  runTicks(game, 30);

  const { player } = game;
  player.x += 120;
  player.facing = 1;

  if (gap) {
    spawnEnemy(game, 'grunt', 1);
    const raider = game.fighters.at(-1);
    Object.assign(raider, { entering: false, x: player.x + gap, y: player.y, hp: 500 });
    raider.ai.cooldown = 999;
  }

  return game;
}

function drawnFramesOnHits(game, id) {
  const { player } = game;
  startMove(game, player, id);

  const frames = [];
  let combo = game.combo.count;
  while (player.move?.id === id) {
    runTicks(game, 1);
    if (game.combo.count > combo) {
      frames.push(heroAnimation(player)[1]);
      combo = game.combo.count;
    }
  }

  return frames;
}

describe('Bokator bare-handed', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('has his leg out at the raider on every blow of the Hurricane Kick', () => {
    const frames = drawnFramesOnHits(fightBareHanded({ gap: 24 }), 'K2');
    expect(frames).toHaveLength(3);
    expect(new Set(frames)).toEqual(new Set([3]));
  });

  it('strikes each blow of the Tiger Rush in a pose of its own', () => {
    const frames = drawnFramesOnHits(fightBareHanded({ gap: 24 }), 'C2');
    expect(frames).toHaveLength(6);
    expect(new Set(frames).size).toBe(6);
  });

  it('holds a charge with his fist drawn back, and with a sword as the others do', () => {
    const poseWith = (weapon) => {
      const game = fightBareHanded();
      game.player.weapon = { id: weapon, durability: null };
      game.ultMeter = 100;

      press(game, 'heavy');
      game.input.held.heavy = true;
      runTicks(game, CHARGED);

      return heroAnimation(game.player);
    };

    expect(poseWith('fists')).toEqual(['flying_fist', 1]);
    expect(poseWith('sword')).toEqual(['cleave', 1]);
  });

  it.each(['UK', 'UL', 'L5'])('throws a raider an arm away up with %s', (id) => {
    const game = fightBareHanded({ gap: 24 });
    startMove(game, game.player, id);
    runTicks(game, 20);
    expect(game.fighters.at(-1).airborne).toBe(true);
  });
});

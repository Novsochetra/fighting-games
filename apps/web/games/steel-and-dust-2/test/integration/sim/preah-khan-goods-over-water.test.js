import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { waterAt } from '../../../src/data/missions/moats.js';
import { openZone, walk, zoneOf } from '../../support/preah-khan-route.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const REACH = 16;
// the loot's own dice, which change with the mission's place on the road: with these a coin comes down at his feet
const LOOT_SEED = 12;

function aboardTheRaft() {
  const { game, zone } = openZone(zoneOf('moat'));
  game.lootSeed = LOOT_SEED;
  const raft = game.boats.find(({ kind }) => kind === 'ropeRaft');
  Object.assign(game.player, { x: raft.x - 14, y: raft.y, facing: 1, airborne: false });
  Object.assign(game.player, { state: 'idle', entering: false });
  game.camera.x = zone.left;
  walk(game, raft.x + 48);

  return { game, raft };
}

const tubOf = (game) => game.breakables.find(({ aboard }) => aboard);
const jarOf = ({ breakables, terrain }) =>
  breakables.find(({ aboard, x }) => !aboard && waterAt(terrain, x));

describe('what the raiders left on the way over the moat', () => {
  beforeEach(() => {
    Math.random = seededRandom(37);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('goes along on the raft, as far from its end at the far quay as at the near one', () => {
    const { game, raft } = aboardTheRaft();
    const tub = tubOf(game);
    const stands = () => [tub.x - raft.x, tub.y - raft.y];
    const before = stands();
    while (!raft.hasLanded) {
      runTicks(game, 1);
    }

    expect(before[1]).toBe(0);
    expect(stands()).toEqual(before);
  });

  it('is struck off the post in passing, and what it held comes down on the raft', () => {
    const { game } = aboardTheRaft();
    const jar = jarOf(game);
    while (Math.abs(jar.x - game.player.x) > REACH) {
      runTicks(game, 1);
    }

    const { coins } = game;
    game.input.pressed.jump = true;
    runTicks(game, 10);
    game.input.pressed.light = true;
    runTicks(game, 8);
    expect(jar.broken).toBe(true);

    runTicks(game, 240);
    expect(game.coins).toBeGreaterThan(coins);
  });
});

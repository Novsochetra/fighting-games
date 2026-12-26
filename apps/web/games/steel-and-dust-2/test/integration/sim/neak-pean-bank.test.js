import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { across, atTheIsland, itIsUp, playMove, shotsOf } from '../../support/false-naga-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const SOON = 600;
const BLOW_TELLS = 80;

function firstHurt(offset) {
  const { game } = atTheIsland({ hero: offset });
  const { player } = game;
  const stand = { x: across(offset), y: groundAt(game.terrain, across(offset)) };
  const { hp } = player;
  for (let tick = 0; tick < SOON; tick++) {
    if (player.hp < hp) {
      return tick;
    }

    Object.assign(player, stand);
    runTicks(game, 1);
  }

  return Infinity;
}

describe("the bank past the False Naga's open pool", () => {
  beforeEach(() => {
    Math.random = seededRandom(97);
  });

  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each([248, 270, 310, 344])('is no refuge: a hero who stands at %i is soon hurt', (offset) => {
    expect(firstHurt(offset)).toBeLessThan(SOON);
  });

  it('is where its tail falls once a hero has fled there, and its wave runs out along it', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 310 });
    game.player.invincible = 9999;
    const { slaps } = playMove(game, boss, 'bladeTail', BLOW_TELLS - 20);
    runTicks(game, Math.max(0, slaps + 2 - boss.moveTime));
    const waves = shotsOf(game, 'falseNagaWave');

    expect(boss.facing).toBe(1);
    expect(waves.map(({ direction }) => direction)).toEqual([1]);
    expect(waves[0].x).toBeGreaterThan(across(264));
  });

  it('is where its neck lies then, for a hero to strike', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 310 });
    game.player.invincible = 9999;
    playMove(game, boss, 'overheats', 40);

    expect(boss.pool.lean.row).toBe(152);
    expect(boss.facing).toBe(1);
  });

  it('has its drones come over it from the gate', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 310 });
    playMove(game, boss, 'droneCall', 14);
    const [leader] = shotsOf(game, 'falseNagaDrone');

    expect(leader.direction).toBe(-1);
    expect(leader.hops[0].from.x).toBeGreaterThan(across(345));
  });
});

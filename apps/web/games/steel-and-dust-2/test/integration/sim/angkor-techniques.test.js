import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { heroMoves } from '../../../src/data/styles/index.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { equipWeapon } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const MOVES = heroMoves('angkor', 'sword');
const hurt = ({ hp, maxHp }) => maxHp - hp;

function fight(offsets = []) {
  const game = createPlayingGame({ settings: { hero: 'angkor' } });
  runTicks(game, 30);
  game.player.x += 60;
  game.player.facing = 1;
  const raiders = offsets.map((offset) => {
    spawnEnemy(game, 'grunt', 1);
    const raider = game.fighters.at(-1);
    Object.assign(raider, { entering: false, x: game.player.x + offset, hp: 400, maxHp: 400 });
    raider.ai.cooldown = 999;

    return raider;
  });

  return { game, raiders };
}

describe("the Angkor Warrior's techniques", () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('are all his dav: a weapon he is handed changes nothing', () => {
    const { game } = fight();
    equipWeapon(game, 'axe');
    expect(game.player.weapon).toEqual({ id: 'sword', durability: Infinity });
  });

  it('rushes down the road behind one great cut that strikes more than once', () => {
    const { game, raiders } = fight([40]);
    const from = game.player.x;
    startMove(game, game.player, 'S1');
    runTicks(game, 40);
    expect(game.player.x - from).toBeGreaterThan(30);
    expect(hurt(raiders[0])).toBeGreaterThan(MOVES.S1.damage);
    expect(raiders[0].state).toBe('juggle');
  });

  it('turns in rings of light that cut on both sides', () => {
    const { game, raiders } = fight([26, -26]);
    startMove(game, game.player, 'S2');
    runTicks(game, 60);
    raiders.forEach((raider) => expect(hurt(raider)).toBeGreaterThan(MOVES.S2.damage * 2));
  });

  it('thrusts many times from where he stands', () => {
    const { game, raiders } = fight([40]);
    startMove(game, game.player, 'S3');
    runTicks(game, 60);
    expect(hurt(raiders[0])).toBeGreaterThan(MOVES.S3.damage * 3);
  });

  it('drops out of the air turning over, and knocks down whoever is under him', () => {
    const { game, raiders } = fight([50]);
    Object.assign(game.player, { y: game.player.y - 50, airborne: true, state: 'air' });
    startMove(game, game.player, 'AS');
    runTicks(game, 24);
    expect(hurt(raiders[0])).toBeGreaterThanOrEqual(MOVES.AS.damage);
    expect(raiders[0].state).toBe('juggle');
  });
});

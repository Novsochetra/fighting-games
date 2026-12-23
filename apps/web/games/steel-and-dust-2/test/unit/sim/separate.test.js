import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { separateFighters } from '../../../src/sim/fighters/separate.js';
import { createLootGame, spawnEnemy } from '../../support/loot-game.js';

const AT = 300;
const originalRandom = Math.random;

beforeEach(() => {
  Math.random = () => 0.9;
});

afterEach(() => {
  Math.random = originalRandom;
});

function crowded(first, second) {
  const { game } = createLootGame();
  const raiders = [spawnEnemy(game, 'sawyer', AT), spawnEnemy(game, 'knife', AT + 4)];
  Object.assign(raiders[0], first);
  Object.assign(raiders[1], second);
  separateFighters(raiders, game.terrain);

  return raiders.map(({ x }) => x);
}

describe('raiders in each other’s way', () => {
  const SAWING = { state: 'attack', move: ENEMY_MOVES.sawPost };

  it('are each moved aside, to either side', () => {
    const [first, second] = crowded({}, {});

    expect(first).toBeLessThan(AT);
    expect(second).toBeGreaterThan(AT + 4);
  });

  it('are not both moved when one is on his knee at a span: the other makes way', () => {
    const [sawyer, knife] = crowded(SAWING, { state: 'idle' });

    expect(sawyer).toBe(AT);
    expect(knife).toBeGreaterThan(AT + 4);
  });

  it('walk on past one on his knee, or a span’s end would be shut to them', () => {
    expect(crowded(SAWING, { state: 'walk' })).toEqual([AT, AT + 4]);
  });
});

import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createLootGame, spawnEnemy } from '../../support/loot-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;

// the hero jumps and dashes in the air, the one dash a jump gives him
function jumpAndDash(game) {
  tap(game, 'jump');
  runTicks(game, 6);
  tap(game, 'dash');
  runTicks(game, 2);
}

function untilHit(game, enemy, limit = 30) {
  const health = enemy.hp;
  for (let tick = 0; tick < limit && enemy.hp === health; tick++) {
    runTicks(game, 1);
  }

  return enemy.hp < health;
}

describe("the hero's air dash", () => {
  beforeEach(() => {
    Math.random = seededRandom(11);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is one a jump while his attacks hit nothing', () => {
    const { game } = createLootGame();
    runTicks(game, 30);
    jumpAndDash(game);

    expect(game.player.airDashUsed).toBe(true);

    tap(game, 'light');
    runTicks(game, 4);

    expect(game.player.airborne).toBe(true);
    expect(game.player.airDashUsed).toBe(true);
  });

  it('comes back when an attack of his lands in the air, so hits and dashes chain', () => {
    const { game } = createLootGame();
    runTicks(game, 30);
    jumpAndDash(game);
    const enemy = spawnEnemy(game, 'knife', game.player.x + game.player.facing * 18);
    enemy.y = game.player.y;

    tap(game, 'light');

    expect(untilHit(game, enemy)).toBe(true);
    expect(game.player.airborne).toBe(true);
    expect(game.player.airDashUsed).toBe(false);
  });
});

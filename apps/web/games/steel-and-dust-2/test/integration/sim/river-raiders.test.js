import { describe, expect, it } from 'vitest';
import { RIVER_RAIDERS } from '../../../src/data/enemies/types/river-raiders.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

function struckBy(kind, moveId, distance) {
  const game = createPlayingGame();
  const { player } = game;
  Object.assign(player, { x: 200, invincible: 0 });
  const raider = spawnRaiderAt(game, kind, { x: 200 + distance, y: player.y });
  startMove(game, raider, moveId);
  const before = player.hp;
  runTicks(game, moveLength(ENEMY_MOVES[moveId]));

  return { cost: before - player.hp, raider, player };
}

describe("the river raiders' blows", () => {
  it.each(Object.entries(RIVER_RAIDERS))(
    'reach a hero from as far off as the %s strikes',
    (kind, { range, attackMove, lungeMove }) => {
      const blow = struckBy(kind, attackMove, range + 4);
      expect(blow.cost, attackMove).toBe(ENEMY_MOVES[attackMove].damage);
      expect(struckBy(kind, lungeMove, 60).cost, lungeMove).toBe(ENEMY_MOVES[lungeMove].damage);
    },
  );

  it('vault onto the spot the hero stood on, and miss one who has left it', () => {
    const game = createPlayingGame();
    game.player.x = 200;
    const raider = spawnRaiderAt(game, 'poler', { x: 260, y: game.player.y });
    startMove(game, raider, 'poleVault');
    runTicks(game, 14);
    game.player.x = 120;
    const before = game.player.hp;
    runTicks(game, 40);

    expect(Math.abs(raider.x - 200)).toBeLessThan(12);
    expect(raider.airborne).toBe(false);
    expect(game.player.hp).toBe(before);
  });
});

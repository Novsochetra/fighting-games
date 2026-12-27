import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { krutArena } from '../../support/krut-arena.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { runTicks } from '../../support/test-game.js';

let court = null;

function turnedToStone() {
  const arena = krutArena({ court });
  const { game, krut } = arena;
  knockOut(game, krut, 1);
  for (let i = 0; i < 1200 && krut.yielding.phase !== 'rest'; i++) {
    runTicks(game, 1);
  }

  return arena;
}

// Bug: Krut keeps the loot of raiders beaten while he turns to stone, and gives it all back in his
// chest. A raider beaten after that was still paid out to him, and the game stopped with an error.
describe('a raider beaten when Krut is already stone', () => {
  beforeAll(() => {
    court = openCourt();
  });
  afterAll(closeCourt);

  it('pays out where he falls, as on any road', () => {
    const { game, left } = turnedToStone();
    const raider = spawnRaiderAt(game, 'runner', { x: left + 60, y: GROUND_Y });
    game.floaters = [];

    expect(() => knockOut(game, raider, 1)).not.toThrow();
    expect(game.floaters.map(({ text }) => text)).toContain('+300');
  });
});

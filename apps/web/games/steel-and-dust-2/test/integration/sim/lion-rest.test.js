import { describe, expect, it } from 'vitest';
import { nearestPlinth, pairGroundAt } from '../../../src/sim/bosses/pair-ground.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { createFighter } from '../../../src/sim/fighters/create-fighter.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { arriveOnTerrace } from '../../support/lion-terrace.js';
import { runTicks } from '../../support/test-game.js';

// a lion set down by hand, as the credits' test and the tour do, has no plinth of its own
function looseLion(game, x) {
  const lion = createFighter('enemy', 'singha', x, groundAt(game.terrain, x));
  game.fighters = [game.player, lion];
  game.boss = lion;

  return lion;
}

describe('a lion beaten with no ground laid out for it', () => {
  it('walks home to the plinth nearest to where it fell and sits there', () => {
    const { game, at } = arriveOnTerrace();
    const lion = looseLion(game, at(150));
    const home = nearestPlinth(pairGroundAt(game, lion.x), lion.x);

    knockOut(game, lion, 1);
    runTicks(game, 600);

    expect(lion.resting.step).toBe('sit');
    expect(lion.x).toBeCloseTo(home, 0);
  });
});

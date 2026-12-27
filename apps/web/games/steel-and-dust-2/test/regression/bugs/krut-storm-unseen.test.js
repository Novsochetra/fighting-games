import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { krutArena, playWhile } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const HALF_A_SECOND = 30;

// how long before he reaches the middle of the screen in his storm his shadow was there
function shadowsLead(arena) {
  const { game, krut, left } = arena;
  const middle = left + 192;
  const seen = {};
  game.player.invincible = 9999;
  startMove(game, krut, 'krutIntoStorm');
  playWhile(arena, () => krut.move?.id !== 'krutInStorm2', {
    watch: (tick) => {
      const shadow = game.projectiles.find(({ kind }) => kind === 'krutShadow');
      if (shadow && Math.abs(shadow.x - middle) < 8) {
        seen.shadow ??= tick;
      }

      if (krut.move?.pass && Math.abs(krut.x - middle) < 8) {
        seen.krut ??= tick;
      }
    },
  });

  return seen.krut - seen.shadow;
}

// only the court has the dust his eyes kindle in: on any other road he came back from past the edge
// with nothing to be seen before him
describe('Krut out of the storm', () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
    closeCourt();
  });

  it('sends his shadow ahead of him on a road with no dust', () => {
    expect(shadowsLead(krutArena())).toBeGreaterThanOrEqual(HALF_A_SECOND);
  });

  it('shows only his eyes in the dust of his court', () => {
    const arena = krutArena({ court: openCourt() });
    expect(shadowsLead(arena)).toBeNaN();
  });
});

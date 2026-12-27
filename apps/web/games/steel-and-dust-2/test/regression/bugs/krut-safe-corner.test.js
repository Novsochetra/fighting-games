import { afterAll, afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { rainFeathers } from '../../../src/sim/hazards/krut-rain.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { krutArena, playWhile } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const RANKS = 5;
// as near the screen's edges as a hero can stand, from its left one
const CORNERS = [6, 378];
// half a feather and half a hero
const TOUCHES = 11;
let court = null;

// his pass ended short of the corner, and his feathers never came down in it: a hero who stood there
// was out of all but the stoop, his ultimate too
describe('a hero in the corner of the court', () => {
  beforeAll(() => {
    court = openCourt();
  });
  afterAll(closeCourt);
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(CORNERS.flatMap((hero) => ['krutSwoop', 'krutFeathers'].map((id) => [id, hero])))(
    'is struck by %s at %i',
    (id, hero) => {
      const arena = krutArena({ court, hero, at: 200 });
      const { player } = arena.game;
      startMove(arena.game, arena.krut, id);
      playWhile(arena, () => player.hp === player.maxHp, { most: 200 });
      expect(player.hp).toBeLessThan(player.maxHp);
    },
  );

  it('finds no spot that every rank of feathers misses, and none that every rank strikes', () => {
    const { game, krut, left } = krutArena({ court });
    const ranks = Array.from({ length: RANKS }, (_, rank) => {
      game.projectiles = [];
      rainFeathers(game, krut, rank);

      return game.projectiles.map((shot) => shot.x - left);
    });

    for (let x = CORNERS[0]; x <= CORNERS[1]; x++) {
      const struck = ranks.filter((spots) => spots.some((spot) => Math.abs(spot - x) < TOUCHES));
      expect(struck.length, `at ${x}`).toBeGreaterThan(0);
      expect(struck.length, `at ${x}`).toBeLessThan(RANKS);
    }
  });

  it.each(CORNERS)('has him land where his shadow lay, not beside it (%i)', (hero) => {
    const arena = krutArena({ court, hero, at: 200 });
    const { game, krut } = arena;
    game.player.invincible = 9999;
    startMove(game, krut, 'krutStoop');
    playWhile(arena, () => krut.moveTime < 78);
    const spot = krut.x;
    playWhile(arena, () => krut.move?.id === 'krutStoop');
    playWhile(arena, () => krut.moveTime < 4);
    expect(krut.x).toBeCloseTo(spot, 1);
  });
});

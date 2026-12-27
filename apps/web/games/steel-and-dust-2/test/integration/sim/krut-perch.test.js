import { afterAll, afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { HEROES } from '../../../src/data/heroes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { krutArena, playWhile } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
let court = null;

// up on his high perch, the feathers he threw from it standing on the floor
function perched(settings) {
  const arena = krutArena({ court, hero: 300, settings });
  arena.game.player.invincible = 9999;
  startMove(arena.game, arena.krut, 'krutPerch');
  playWhile(arena, () => arena.krut.move?.id !== 'krutPerchRest');
  runTicks(arena.game, 40);

  return arena;
}

const standing = (game) => game.projectiles.filter((shot) => shot.kind === 'krutFeatherStuck');

describe('Krut on his perches', () => {
  beforeAll(() => {
    court = openCourt();
  });
  afterAll(closeCourt);
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(HEROES.map(({ id }) => id))('is out of reach of the ultimate of %s', (hero) => {
    const { game, krut } = perched({ hero });
    const { hp } = krut;
    game.ultMeter = 100;
    game.input.pressed.ult = true;
    runTicks(game, 90);
    expect([krut.hp, krut.move?.onHighPerch]).toEqual([hp, true]);
  });

  it('is out of reach of a jumping blow on the high one, and not on the low one', () => {
    const struckAt = (id) => {
      const arena = krutArena({ court });
      const { game, krut } = arena;
      startMove(game, krut, id);
      playWhile(arena, () => krut.moveTime < 30 || krut.move.legs);
      const { hp } = krut;
      for (let i = 0; i < 60; i++) {
        Object.assign(game.player, { x: krut.x - 18, facing: 1, invincible: 9 });
        game.input.pressed.jump = i === 0;
        game.input.pressed.light = i > 6 && i % 6 === 0;
        runTicks(game, 1);
      }

      return hp - krut.hp;
    };

    expect(struckAt('krutPerch')).toBe(0);
    expect(struckAt('krutLowPerch')).toBeGreaterThan(0);
  });

  it('is brought down on a knee by his own feather struck back', () => {
    const arena = perched();
    const { game, krut } = arena;
    const [feather] = standing(game);
    const { hp } = krut;
    Object.assign(game.player, { x: feather.x - 18, y: GROUND_Y, facing: 1 });
    game.input.pressed.light = true;
    playWhile(arena, () => krut.state !== 'juggle', { most: 120 });
    expect(krut.hp).toBe(hp - 16);
    playWhile(arena, () => krut.move?.id !== 'krutKneel', { most: 120 });
    expect(krut.y).toBe(GROUND_Y);

    playWhile(arena, () => krut.move, { most: 120 });
    runTicks(game, 40);
    expect(krut.y).toBeLessThan(GROUND_Y - 20);
  });
});

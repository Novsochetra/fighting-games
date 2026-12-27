import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { callReinforcements } from '../../../src/sim/stage/reinforcements.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { inHisCourt } from '../../support/garuda-court.js';
import { playWhile } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const LONG_AFTER = 1000;
const NOBODY_CALLED = ['krutIntoStorm', 'krutStormSwoop', 'krutTempest', 'krutRain', 'krutSpent'];

const devilsOf = ({ projectiles }) => projectiles.filter(({ kind }) => kind === 'dustDevil');
const helpersOf = ({ fighters }) =>
  fighters.filter(({ side, def }) => side === 'enemy' && !def.boss);

function helperAt({ game, left }, kind, at) {
  const x = left + at;

  return spawnRaiderAt(game, kind, { x, y: groundAt(game.terrain, x) });
}

describe('one blow at a time in the court of Krut', () => {
  beforeEach(() => {
    Math.random = seededRandom(29);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  // the second one came over the hero 45 to 59 ticks after the first had thrown him
  it('blows both dust devils of a gale out once either has thrown the hero', () => {
    const arena = inHisCourt({ hero: 200, at: 300 });
    const { game, krut } = arena;
    startMove(game, krut, 'krutGale');
    runTicks(game, 6);
    expect(devilsOf(game)).toHaveLength(2);

    playWhile(arena, () => game.player.hp === game.player.maxHp, { most: 400 });
    const { hp, maxHp } = game.player;
    expect(hp).toBeLessThan(maxHp);
    runTicks(game, 14);
    expect(devilsOf(game)).toHaveLength(0);
  });

  it('keeps the devils of a gale out of the dust at the ends, where nobody would see them', () => {
    const arena = inHisCourt({ hero: 330, at: 220 });
    const { game, krut, left } = arena;
    Object.assign(krut, { facing: 1, hp: krut.maxHp * 0.4 });
    game.storm = { left: 64, right: 84 };
    krut.ai.kit.shownAt = { krutSwoop: 0, krutRear: 0, krutFeathers: 0 };
    game.player.invincible = LONG_AFTER;
    startMove(game, krut, 'krutGale');
    playWhile(arena, () => devilsOf(game).length === 0);
    const seen = [];
    playWhile(arena, () => devilsOf(game).length > 0, {
      watch: () => seen.push(...devilsOf(game).map(({ x }) => x - left)),
    });

    expect(Math.min(...seen)).toBeGreaterThanOrEqual(64);
    expect(Math.max(...seen)).toBeLessThanOrEqual(384 - 84);
  });

  // a bulwark came in on the hero while the feathers fell, and struck him into them
  it.each(NOBODY_CALLED)('calls nobody in %s', (id) => {
    const { game, krut } = inHisCourt();
    startMove(game, krut, id);
    game.stage.reinforcementTimer = LONG_AFTER;
    callReinforcements(game);

    expect(game.stage.spawnQueue).toEqual([]);
  });

  it('has those already there strike nobody while the feathers fall', () => {
    const arena = inHisCourt({ hero: 200, at: 200 });
    const { game, krut } = arena;
    const helpers = ['shield', 'runner'].map((kind, i) => helperAt(arena, kind, 130 - i * 24));
    helpers.forEach((raider) => {
      Object.assign(raider.ai, { cooldown: 0 });
    });
    const struck = new Set();
    startMove(game, krut, 'krutTempest');
    playWhile(arena, () => ['krutTempest', 'krutRain'].includes(krut.move?.id), {
      watch: () => {
        game.player.invincible = LONG_AFTER;
        helpersOf(game).forEach(({ move }) => struck.add(move?.id));
      },
    });

    expect([...struck]).toEqual([undefined]);
  });

  it('has one Bulwark at a time', () => {
    const arena = inHisCourt();
    const { game } = arena;
    helperAt(arena, 'shield', 90);
    const called = new Set();
    for (let i = 0; i < 40; i++) {
      game.stage.reinforcementTimer = LONG_AFTER;
      callReinforcements(game);
      game.stage.spawnQueue.splice(0).forEach(({ kind }) => called.add(kind));
    }

    expect([...called]).toEqual(['runner']);
  });

  // on a phone they struck from under the stick, before anybody saw them
  it('has them strike from 70 px inside the screen, or once they have been there a while', () => {
    const arena = inHisCourt({ hero: 62, at: 330 });
    const { game, left } = arena;
    const bulwark = helperAt(arena, 'shield', 34);
    Object.assign(bulwark, { hasToken: true });
    bulwark.ai.cooldown = 0;
    const struckAt = () => {
      game.player.x = left + 62;
      game.player.invincible = LONG_AFTER;

      return bulwark.move === null;
    };
    const waited = playWhile(arena, struckAt, { most: 600 });

    expect(waited).toBeGreaterThan(180);
    expect(waited).toBeLessThan(400);
  });
});

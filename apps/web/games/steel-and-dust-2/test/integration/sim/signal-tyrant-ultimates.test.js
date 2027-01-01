import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HEROES } from '../../../src/data/heroes.js';
import { raiseComboThorns } from '../../../src/sim/summons/thorns.js';
import { seededRandom } from '../../support/seeded-random.js';
import { arena, duelWithSignalTyrant, heal } from '../../support/signal-tyrant-duel.js';
import { tap } from '../../support/test-game.js';
import { watchUltimate } from '../../support/ult-field.js';

const originalRandom = Math.random;
const ON_THE_SLAB = 120;
const FLOOR = 136;

function onTheSlab(hero) {
  const game = duelWithSignalTyrant();
  game.settings.hero = hero;
  const place = { x: arena + ON_THE_SLAB, y: FLOOR, airborne: false, vx: 0, vy: 0 };
  Object.assign(game.player, { ...place, facing: 1 });
  Object.assign(game.boss, { x: arena + ON_THE_SLAB + 50, move: null, state: 'idle' });
  heal(game);

  return game;
}

describe('a hero on the slab over the dig, with the Signal Tyrant before him', () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(HEROES.map(({ id }) => id))('%s: his ultimate runs on the slab and strikes', (id) => {
    const game = onTheSlab(id);
    const { hp } = game.boss;
    game.ultMeter = 100;
    tap(game, 'ult');
    expect(game.player.state).toBe('ult');

    let lowest = -Infinity;
    watchUltimate(game, ({ player }) => {
      lowest = Math.max(lowest, player.y);
    });
    expect(lowest).toBeLessThanOrEqual(FLOOR + 6);
    expect(game.boss.hp).toBeLessThan(hp - 5);
  });

  it('has the thorns of a combo come up at his feet', () => {
    const game = onTheSlab('moss');
    raiseComboThorns(game, game.player, { count: 2 });
    expect(game.summons.map(({ y }) => y)).toEqual([FLOOR, FLOOR]);
  });
});

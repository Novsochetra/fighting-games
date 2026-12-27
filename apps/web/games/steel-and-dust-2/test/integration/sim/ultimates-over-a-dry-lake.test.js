import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HEROES } from '../../../src/data/heroes.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks, tap } from '../../support/test-game.js';
import { raiders, watchUltimate } from '../../support/ult-field.js';

const originalRandom = Math.random;
const OUT_ON_THE_BED = 260;

// the hero on the elephant's back out on the bed, with three raiders beside him
function rideOut(hero) {
  const { game } = openZone(zoneOf('baray'));
  game.settings.hero = hero;
  const boat = game.boats.find(({ kind }) => kind === 'elephant');
  for (let i = 0; i < OUT_ON_THE_BED; i++) {
    Object.assign(game.player, { x: boat.x + 60, y: boat.y, airborne: false, entering: false });
    runTicks(game, 1);
    game.fighters = [game.player];
    game.stage.spawnQueue = [];
  }

  for (const aside of [-40, -24, 24]) {
    spawnEnemy(game, 'grunt', 1);
    const raider = raiders(game).at(-1);
    const place = { x: game.player.x + aside, y: boat.y, entering: false, airborne: false };
    Object.assign(raider, { ...place, hp: 400, maxHp: 400 });
    raider.ai.cooldown = 999;
  }

  return { game, boat, met: raiders(game) };
}

describe('an ultimate on the elephant over the dry baray', () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(HEROES.map(({ id }) => id))('of %s runs on the deck, not on the bed under it', (id) => {
    const { game, boat, met } = rideOut(id);
    game.ultMeter = 100;
    tap(game, 'ult');
    expect(game.player.state).toBe('ult');

    let lowest = -Infinity;
    watchUltimate(game, ({ player }) => {
      lowest = Math.max(lowest, player.y);
    });
    expect(lowest).toBeLessThanOrEqual(boat.y + 1);
    expect(met.map(({ hp, maxHp }) => hp < maxHp)).toEqual([true, true, true]);

    runTicks(game, 30);
    expect(game.player).toMatchObject({ y: boat.y, airborne: false });
  });
});

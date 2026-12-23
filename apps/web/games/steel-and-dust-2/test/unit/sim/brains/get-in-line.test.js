import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { floorBelow } from '../../../../src/sim/stage/terrain.js';
import { missionOf } from '../../../../src/sim/stage/mission.js';
import { clearedZone } from '../../../support/beng-mealea-route.js';
import { stand } from '../../../support/ride-game.js';
import { seededRandom } from '../../../support/seeded-random.js';
import { tick } from '../../../../src/sim/tick.js';

const originalRandom = Math.random;
const TEN_SECONDS = 600;
// the dry stone of the sunken court, and the treads four steps up from it
const PIT = 968;
const TREADS = 1108;

beforeEach(() => {
  Math.random = seededRandom(24);
});

afterEach(() => {
  Math.random = originalRandom;
});

function fieldWith(kind, at, heroAt) {
  const { game, zone } = clearedZone('field');
  game.arena = { left: zone.right - 384, right: zone.right };
  game.camera.x = zone.right - 384;
  stand(game, game.player, zone.left + heroAt);
  const x = zone.left + at;
  const raider = spawnRaiderAt(game, kind, { x, y: floorBelow(game.terrain, x, 170) });

  return { game, raider, x: game.player.x };
}

function watchedBelowHero({ game, raider, x }) {
  const seen = { top: raider.y, throws: 0 };
  let last = null;
  for (let i = 0; i < TEN_SECONDS; i++) {
    Object.assign(game.player, { x, hp: 100, invincible: 99 });
    tick(game);
    seen.top = Math.min(seen.top, raider.y);
    seen.throws += raider.move && raider.move !== last ? 1 : 0;
    last = raider.move;
  }

  return seen;
}

describe('one who throws, with the hero too far over him to throw at', () => {
  // Bug: he held his distance in the sunken court, and his wave never ended.
  it.each(['bomber', 'sling', 'roller'])('comes up to where he can: %s', (kind) => {
    const field = fieldWith(kind, PIT, TREADS);
    const from = field.raider.y;
    const { top, throws } = watchedBelowHero(field);

    expect(from - field.game.player.y).toBeGreaterThan(50);
    expect(top).toBeLessThan(from - 30);
    expect(throws).toBeGreaterThan(1);
  });

  it('stays where he is on a road that does not ask for it', () => {
    const field = fieldWith('bomber', PIT, TREADS);
    const mission = missionOf(field.game);
    mission.throwersClimb = false;
    const { throws } = watchedBelowHero(field);
    mission.throwersClimb = true;

    expect(throws).toBe(0);
  });
});

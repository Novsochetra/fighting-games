import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
// the stub left standing at the bridge's end, 32 wide, with the road a step over its far end
const STUB = { left: 4416, right: 4448 };
const OVERHANG = 5;
const BODY = 18;

function atTheStub(kind, x, facing) {
  const { game, zone } = openZone(zoneOf('wall'));
  stand(game, game.player, 4520);
  Object.assign(game, { arena: { left: zone.left, right: zone.right }, covers: [] });
  Object.assign(game.stage, { waveIndex: zone.waves.length - 1 });
  game.camera.x = 4240;
  game.fighters = [game.player];
  game.terrain.platforms = game.terrain.platforms.filter(
    (deck) => deck.x + deck.width <= 4300 || deck.x >= STUB.left,
  );
  const raider = spawnRaiderAt(game, kind, { x, y: floorBelow(game.terrain, x, 0) });
  raider.facing = facing;

  return { game, raider };
}

describe('a body at the end of a deck', () => {
  beforeEach(() => {
    Math.random = seededRandom(7);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('slides back until next to none of it lies in the air', () => {
    const { game, raider } = atTheStub('knife', STUB.left + 2, 1);
    const { y } = raider;
    Object.assign(raider, { hp: 0, state: 'ko', koBounced: true, stateTime: 0 });
    runTicks(game, 30);

    expect(raider.y).toBe(y);
    expect(raider.x - BODY).toBeGreaterThanOrEqual(STUB.left - OVERHANG);
  });
});

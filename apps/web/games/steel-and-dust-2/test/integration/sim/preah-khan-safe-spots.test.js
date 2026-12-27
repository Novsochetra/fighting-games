import { describe, expect, it } from 'vitest';
import { seededRandom } from '../../support/seeded-random.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { stand } from '../../support/ride-game.js';
import { FENCE } from '../../../src/data/lake-hazards.js';
import { tick } from '../../../src/sim/tick.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';

const LONG = 3000;

// he stands still at a spot of the zone, on the highest road there, while its first wave is up
function blowsAt(scene, offset, difficulty) {
  Math.random = seededRandom(7);
  const { game, zone } = openZone(zoneOf(scene));
  const hero = game.player;
  game.settings.difficulty = difficulty;
  stand(game, hero, zone.left + offset);
  hero.y = floorBelow(game.terrain, hero.x, -Infinity);
  game.camera.x = hero.x - 160;
  Object.assign(game.stage, { roadFrom: zone.left - 300 });
  // nobody is past a gate that still stands
  game.fences
    .filter(({ x }) => x < hero.x)
    .forEach((fence) => Object.assign(fence, { hits: FENCE.hits }));

  let late = 0;
  for (let i = 0; i < LONG; i++) {
    tick(game);
    late += i > LONG / 3 && hero.hp < hero.maxHp ? 1 : 0;
    hero.hp = hero.maxHp;
  }

  return late;
}

// each of these was a place to stand for ever: past the gate, on the lookout over the scaffold, between the
// barricade and the breach, on the steps of the court
describe('a hero who stands still on the road of Preah Khan', () => {
  const { random } = Math;

  it.each([
    ['road', 1128, 1],
    ['road', 824, 0],
    ['wall', 408, 1],
    ['wall', 920, 1],
    ['wall', 920, 0],
    ['gallery', 744, 1],
    ['gallery', 936, 0],
  ])('is found and struck at %s %i, on difficulty %i', (scene, offset, difficulty) => {
    const late = blowsAt(scene, offset, difficulty);
    Math.random = random;

    expect(late).toBeGreaterThan(0);
  });
});

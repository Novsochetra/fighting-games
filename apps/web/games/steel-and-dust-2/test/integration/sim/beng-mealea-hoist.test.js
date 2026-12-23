import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { isRiding } from '../../../src/sim/stage/exits.js';
import { tick } from '../../../src/sim/tick.js';
import { boardRide, zoneOf } from '../../support/beng-mealea-route.js';
import { seededRandom } from '../../support/seeded-random.js';

// Bug: the Ap was put into her court as the hoist set off. As raiders come aboard on it the world goes
// on, so she thought and struck all the way up without being drawn: her hair and her wisps found heroes
// on the deck, two of them beat her unseen and then met her a second time, and her card never came.
const originalRandom = Math.random;
const LONGEST_RIDE = 2400;
const ARRIVES = 600;

beforeEach(() => {
  Math.random = seededRandom(24);
});

afterEach(() => {
  Math.random = originalRandom;
});

const herselfIn = (game) => game.fighters.filter(({ def }) => def.boss);
const aboard = (game) => game.fighters.filter(({ onRide, state }) => onRide && state !== 'ko');
const lostBy = (heroes) => heroes.reduce((lost, { hp, maxHp }) => lost + maxHp - hp, 0);

function rideUp(partner) {
  const { game } = boardRide('passages', partner);
  let bosses = 0;
  tick(game);
  for (let i = 0; i < LONGEST_RIDE && isRiding(game); i++) {
    aboard(game).forEach((raider) => knockOut(game, raider, 1));
    tick(game);
    bosses = Math.max(bosses, herselfIn(game).length);
  }

  return { game, bosses, lost: lostBy(heroesOf(game)) };
}

function waitForHer(game) {
  const met = new Set();
  let card = null;
  for (let i = 0; i < ARRIVES; i++) {
    tick(game);
    heroesOf(game).forEach((hero) => Object.assign(hero, { hp: hero.maxHp }));
    herselfIn(game).forEach((one) => met.add(one));
    card = game.banner?.text === 'The Ap' ? game.banner : card;
  }

  return { met: [...met], card };
}

describe.each([
  ['one hero', null],
  ['two heroes', 'ember'],
])('the block hoist under %s', (_, partner) => {
  it('has nothing of the Ap about it: she is not in her court till they are', () => {
    const { game, bosses, lost } = rideUp(partner);

    expect(game.stage.zoneIndex).toBe(zoneOf('sanctuary'));
    expect(bosses).toBe(0);
    expect(lost).toBe(0);
  });

  it('sets them down before one Ap, who comes with her card and her bar', () => {
    const { met, card } = waitForHer(rideUp(partner).game);

    expect(met).toHaveLength(1);
    expect(card).not.toBeNull();
    expect(met[0].shown).toBe(true);
  });
});

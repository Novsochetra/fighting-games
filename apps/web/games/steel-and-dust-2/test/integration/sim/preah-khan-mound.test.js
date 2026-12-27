import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { pendingAmbushes } from '../../../src/sim/stage/ambush.js';
import { screenEdges } from '../../../src/sim/fighters/arena-bounds.js';
import { tick } from '../../../src/sim/tick.js';
import { PREAH_KHAN, meetZone, openZone, zoneOf } from '../../support/preah-khan-route.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';

const ROAD = zoneOf('road');
const { waves } = PREAH_KHAN.zones[ROAD];
const DIGS = waves.findIndex(({ ambush }) => ambush === 'burrow');
const [KIND] = waves[DIGS].kinds;

const originalRandom = Math.random;
beforeEach(() => {
  Math.random = seededRandom(490);
});
afterEach(() => {
  Math.random = originalRandom;
});

const raidersOf = ({ fighters }) => fighters.filter(({ side }) => side === 'enemy');
const moundOf = ({ projectiles }) => projectiles.find(({ kind }) => kind === 'mound');

// the raider has just dug himself in, the waves before his beaten
function dugIn(partner) {
  const { game } = openZone(ROAD, { partner });
  heroesOf(game).forEach((hero, i) => stand(game, hero, waves[DIGS].at + 40 - i * 20));
  game.camera.x = waves[DIGS].at - 120;
  tick(game);
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));
  game.fighters = heroesOf(game);
  Object.assign(game.stage, { waveIndex: DIGS - 1, waveDelay: 0, spawnQueue: [] });
  for (let i = 0; i < 200 && !moundOf(game); i++) {
    tick(game);
  }

  return { game, mound: moundOf(game) };
}

// the picture stands so far past the middle of his heap
function lookPast(game, mound, by) {
  heroesOf(game).forEach((hero, i) => {
    stand(game, hero, mound.x + 200 - i * 20);
    Object.assign(hero, { hp: hero.maxHp, invincible: 9 });
  });
  game.camera.x = mound.x + by;
}

function until(game, isDone, each = () => {}) {
  for (let i = 0; i < 400 && !isDone(); i++) {
    each();
    tick(game);
  }
}

describe('the raider under the dry stream', () => {
  it.each([
    ['one hero', {}],
    ['one hero on the low way', { low: true }],
    ['two heroes', { partner: 'ember' }],
    ['two heroes on the low way', { partner: 'ember', low: true }],
  ])('comes up once, as all the others do, to %s running through without a halt', (_, how) => {
    const { game, met, left } = meetZone(ROAD, { ...how, run: true });
    const all = waves.flatMap(({ kinds, standing = [], fromNormal = {} }) => [
      ...kinds,
      ...(fromNormal.kinds ?? []),
      ...[...standing, ...(fromNormal.standing ?? [])].map(({ kind }) => kind),
    ]);

    expect(left.map(({ kind }) => kind)).toEqual([]);
    expect(met.sort()).toEqual(all.sort());
    expect(game.stage.zoneIndex).toBeGreaterThan(ROAD);
  });

  it.each([[undefined], ['ember']])(
    'walks in from behind once they have left his heap, and is counted as one all the while (%s)',
    (partner) => {
      const { game, mound } = dugIn(partner);
      const counts = [];
      until(
        game,
        () => raidersOf(game).some(({ entering }) => entering === false),
        () => {
          lookPast(game, mound, 60);
          counts.push(pendingAmbushes(game) + raidersOf(game).length);
        },
      );

      expect(new Set(counts)).toEqual(new Set([1]));
      expect(raidersOf(game).map(({ kind }) => kind)).toEqual([KIND]);
      expect(moundOf(game)).toBeUndefined();
      expect(game.stage.waveIndex).toBe(DIGS);
    },
  );

  // Bug: he was set down inside the picture's edge, up to 40 px from the heap he came out of
  it('comes up out of his own heap, and walks in, when only its rim is in the picture', () => {
    const { game, mound } = dugIn();
    until(
      game,
      () => mound.eruptAt > 0,
      () => lookPast(game, mound, 24),
    );
    const [raider] = raidersOf(game);

    expect(Math.abs(raider.x - mound.x)).toBeLessThanOrEqual(1);
    expect(raider.x).toBeLessThan(screenEdges(game).left);

    const strides = [];
    until(
      game,
      () => !raider.entering,
      () => {
        lookPast(game, mound, 24);
        strides.push(raider.x);
      },
    );
    expect(raider.entering).toBe(false);
    expect(Math.max(...strides.map((x, i) => x - (strides[i - 1] ?? x)))).toBeLessThan(6);
  });
});

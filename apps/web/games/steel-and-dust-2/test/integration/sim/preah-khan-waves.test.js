import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PREAH_KHAN, meetZone, zoneOf } from '../../support/preah-khan-route.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const menOf = ({ kinds = [], standing = [], fromNormal }) => [
  ...kinds,
  ...standing.map(({ kind }) => kind),
  ...(fromNormal ? menOf(fromNormal) : []),
];
const menIn = ({ waves }) => waves.flatMap(menOf);

describe('every raider on foot on the road to Preah Khan', () => {
  beforeEach(() => {
    Math.random = seededRandom(2323);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each([
    ['road', false],
    ['road', true],
    ['wall', false],
    ['wall', true],
    ['gallery', false],
    ['gallery', true],
  ])('comes up to a hero who crosses the %s, whichever way he takes (low: %s)', (scene, low) => {
    const index = zoneOf(scene);
    const { met, left } = meetZone(index, { low });

    expect(left.map(({ kind }) => kind)).toEqual([]);
    expect(met.sort()).toEqual(menIn(PREAH_KHAN.zones[index]).sort());
  });
});

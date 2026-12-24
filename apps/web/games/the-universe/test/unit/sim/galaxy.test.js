import { describe, expect, it } from 'vitest';
import {
  galaxyByKey,
  homeStar,
  starState,
  starsAround,
  systemOf,
} from '../../../src/sim/galaxy.js';
import { DEFAULTS } from '../../../src/sim/universe.js';

const HOME_BORN = 1000;
const LATER = 4400;

const starsNearHome = () => {
  const home = homeStar(DEFAULTS);

  return starsAround(DEFAULTS, galaxyByKey(DEFAULTS, home.g), home, LATER);
};

describe('the stars of a seed', () => {
  it('puts the same stars in the same places each time', () => {
    const places = () => starsNearHome().map(({ id, name, x, y, z }) => [id, name, x, y, z]);

    expect(places().length).toBeGreaterThan(20);
    expect(places()).toEqual(places());
  });

  it('gives every living star a system of its own to visit', () => {
    const alive = starsNearHome()
      .filter((star) => star.id !== 'home' && starState(star, LATER) === 'alive')
      .slice(0, 10);
    const seeds = alive.map((star) => systemOf(star).seed);

    expect(alive.length).toBeGreaterThan(0);
    expect(new Set(seeds).size).toBe(alive.length);
  });

  it('has the first star alive once its planets are born', () => {
    expect(['new', 'alive']).toContain(starState(homeStar(DEFAULTS), HOME_BORN + 100));
  });
});

import { describe, expect, it } from 'vitest';
import { galaxyByKey, homeStar, starsAround, systemOf } from '../../src/sim/galaxy.js';
import { isAlone } from '../../src/sim/star-fate.js';
import { DEFAULTS, Universe } from '../../src/sim/universe.js';

const NOW = 4400;
const AFTER_DEATH = 200;

function starsNearHome() {
  const home = homeStar(DEFAULTS);

  return starsAround(DEFAULTS, galaxyByKey(DEFAULTS, home.g), home, NOW);
}

describe('stars with no planets', () => {
  it('stand among the stars with planets, but the first star keeps its own', () => {
    const stars = starsNearHome();
    const alone = stars.filter(isAlone);

    expect(alone.length).toBeGreaterThan(stars.length * 0.2);
    expect(alone.length).toBeLessThan(stars.length * 0.8);
    expect(isAlone(homeStar(DEFAULTS))).toBe(false);
  });

  it('live and die with no planet in their system', () => {
    const star = starsNearHome().find((each) => isAlone(each) && each.id !== 'home');
    const universe = new Universe(systemOf(star));

    universe.goto(universe.end + AFTER_DEATH);

    expect(universe.planets).toEqual([]);
    expect(universe.t).toBe(universe.end + AFTER_DEATH);
  });
});

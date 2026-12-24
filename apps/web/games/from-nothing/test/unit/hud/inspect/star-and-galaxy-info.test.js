import { describe, expect, it } from 'vitest';
import { galaxyInfo } from '../../../../src/hud/inspect/galaxy-info.js';
import { harborAmong } from '../../../../src/hud/inspect/harbor.js';
import { starInfo } from '../../../../src/hud/inspect/star-info.js';
import { galaxyAt, historyOf } from '../../../../src/sim/galaxy-history.js';
import { galaxyByKey, homeStar, starEnd, systemOf } from '../../../../src/sim/galaxy.js';
import { DEFAULTS } from '../../../../src/sim/universe.js';

const home = homeStar(DEFAULTS);
const system = systemOf(home) ?? DEFAULTS;
const galaxy = galaxyByKey(DEFAULTS, home.g);
const factsIn = ({ facts }) => Object.fromEntries(facts.map(({ name, value }) => [name, value]));
const starAt = (now, distance = 0) => starInfo(home, { system, now, story: 'Here.', distance });
const galaxyInfoAt = (now, distance) =>
  galaxyInfo(galaxy, galaxyAt(galaxy, now), { now, distance });

describe('the facts of a star', () => {
  it('follow its life: forming, newborn, grown and dead', () => {
    expect(starAt(home.born - 100).kind).toContain('still forming');
    expect(factsIn(starAt(home.born - 100))['Lights up in']).toBe('100 million years');
    expect(starAt(home.born + 10).kind).toContain('Newborn');
    expect(factsIn(starAt(home.born + 2000)).Age).toBe('2.0 billion years');

    const dead = starAt(starEnd(home) + 10);
    expect(dead.kind).toContain('once a');
    expect(factsIn(dead)['Time left']).toBeUndefined();
  });

  it('has a distance only away from it, and no moons when it is alone', () => {
    expect(factsIn(starAt(3000)).Distance).toBeUndefined();
    expect(factsIn(starAt(3000, 20)).Distance).toBe('3000 light years');

    const alone = starInfo({ ...home, planets: 0 }, { system, now: 3000, story: '', distance: 0 });
    expect(factsIn(alone)).toMatchObject({ Planets: 'None' });
    expect(factsIn(alone).Moons).toBeUndefined();
  });
});

describe('the facts of a galaxy', () => {
  it('tells what it is, how far, and what comes next', () => {
    const { crash } = historyOf(galaxy);
    const info = galaxyInfoAt(crash.time - 100, 1000);

    expect(info.title).toBe(`${galaxy.name} galaxy`);
    expect(factsIn(info).Distance).toBe('150 thousand light years');
    expect(factsIn(info)['In 100 million years']).toContain('crashes into');
  });

  it('says so when you are in it', () => {
    expect(factsIn(galaxyInfoAt(1500, 0)).Distance).toBe('You are in it');
  });
});

describe('the star a trip to a galaxy ends at', () => {
  const now = 3000;
  const lit = { kind: 'sun', mass: 1, born: 2000, planets: 0 };
  const alone = { ...lit, id: 'alone' };
  const family = { ...lit, id: 'family', planets: 4 };
  const unborn = { ...lit, id: 'unborn', born: 9000, planets: 4 };

  it('is one seen before, else one with planets, else any that shines', () => {
    const stars = [unborn, alone, family];

    expect(harborAmong(stars, { now, visited: { alone: {} } })).toBe(alone);
    expect(harborAmong(stars, { now, visited: {} })).toBe(family);
    expect(harborAmong([unborn, alone], { now, visited: {} })).toBe(alone);
    expect(harborAmong([unborn], { now, visited: {} })).toBeNull();
  });
});

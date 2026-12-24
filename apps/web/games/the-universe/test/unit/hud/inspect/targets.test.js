import { describe, expect, it } from 'vitest';
import {
  placeOf,
  planetTarget,
  starTarget,
  thingsInView,
} from '../../../../src/hud/inspect/targets.js';

const lit = { kind: 'sun', mass: 1, born: 1000, x: 0, y: 0, z: 0 };
const HOME = { ...lit, id: 'home', name: 'Ellon' };
const AWAY = { ...lit, id: 'away', name: 'Lunis' };
const UNBORN = { ...lit, id: 'unborn', name: 'Xesk', born: 9000 };
const ORTH = { i: 0, name: 'Orth', radius: 10 };
const LOST = { i: 1, name: 'Ulnis', radius: 10, lost: true };
const HERE = { key: 'here', name: 'Sador', born: 300 };
const SARIA = { key: 'saria', name: 'Saria', born: 300 };
const YOUNG = { key: 'young', name: 'Orlon', born: 9000 };

const point = { clone: () => ({ set: (...place) => place }) };
const seenAt = (distance) => () => ({ x: 400, y: 300, d: distance });

const uiIn = ({ chart, voyage, distance = 100, ...game }) => ({
  off: 0,
  s: { star: HOME },
  g: {
    T: 3000,
    lowness: 0,
    planets: [ORTH, LOST],
    sun: { size: 20 },
    cam: { fov: 90 },
    size: { w: 1000, h: 800 },
    chart: { center: point, stars: [HOME, AWAY, UNBORN], galaxies: [HERE, SARIA, YOUNG], ...chart },
    voyage: {
      ratio: 0.5,
      gal: HERE,
      around: () => [{ q: AWAY }],
      see: seenAt(5),
      away: () => 8,
      ...voyage,
    },
    project: seenAt(distance),
    screen: seenAt(distance),
    planetPos: () => ({}),
    ...game,
  },
});
const namesIn = (game) => thingsInView(uiIn(game)).map(({ name }) => name);

describe('the things in view', () => {
  it('on the map are the stars or the galaxies that exist by now', () => {
    expect(namesIn({ mode: 'map', chart: { level: 'stars' } })).toEqual(['Ellon', 'Lunis']);
    expect(namesIn({ mode: 'map', chart: { level: 'universe' } })).toEqual(['Sador', 'Saria']);
    expect(namesIn({ mode: 'map', chart: { level: 'galaxy' } })).toEqual([]);
  });

  it('round a star are its planets that are left, and itself', () => {
    expect(namesIn({ mode: 'orbit' })).toEqual(['Orth', 'Ellon']);
    expect(namesIn({ mode: 'orbit', T: 900 })).toEqual([]);
  });

  it('from the ship are the other stars too, unless it flies low', () => {
    expect(namesIn({ mode: 'ship' })).toEqual(['Orth', 'Ellon', 'Lunis']);
    expect(namesIn({ mode: 'ship', lowness: 0.9 })).toEqual(['Orth', 'Ellon']);
  });

  it('in open space are stars and other galaxies, and outside the galaxy only galaxies', () => {
    expect(namesIn({ mode: 'deep' })).toEqual(['Lunis', 'Saria']);
    expect(namesIn({ mode: 'deep', voyage: { ratio: 2 } })).toEqual(['Sador', 'Saria']);
  });

  it('on the ground are none', () => {
    expect(namesIn({ mode: 'ground' })).toEqual([]);
  });
});

describe('the place of a thing on the screen', () => {
  const orth = planetTarget(ORTH, HOME);

  it('is as wide as a planet looks, and never too small to hit', () => {
    expect(placeOf(uiIn({ mode: 'orbit', distance: 50 }), orth).radius).toBeCloseTo(81.6, 1);
    expect(placeOf(uiIn({ mode: 'orbit', distance: 5000 }), orth).radius).toBe(12);
  });

  it('is none for a planet that fills the screen, is lost, or is behind', () => {
    expect(placeOf(uiIn({ mode: 'orbit', distance: 12 }), orth)).toBeNull();
    expect(placeOf(uiIn({ mode: 'orbit', distance: 9 }), orth)).toBeNull();
    expect(placeOf(uiIn({ mode: 'orbit' }), planetTarget(LOST, HOME))).toBeNull();
    expect(placeOf(uiIn({ mode: 'orbit', screen: () => null }), orth)).toBeNull();
  });

  it('is a ball for your own star, and a point for one far away', () => {
    expect(placeOf(uiIn({ mode: 'orbit' }), starTarget(HOME)).radius).toBeCloseTo(81.6, 1);
    expect(placeOf(uiIn({ mode: 'ship' }), starTarget(AWAY))).toMatchObject({
      radius: 14,
      haze: 2,
    });
    expect(placeOf(uiIn({ mode: 'map' }), starTarget(HOME)).radius).toBe(14);
  });
});

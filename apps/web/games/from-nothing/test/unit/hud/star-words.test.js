import { describe, expect, it } from 'vitest';
import {
  arrivalWords,
  backWords,
  deathWords,
  familyWords,
  flightWords,
  newbornWords,
  placeWords,
  visitWords,
} from '../../../src/hud/star-words.js';

const lone = { name: 'Gador', seed: 'gador', kind: 'red', mass: 15, planets: 0 };
const withPlanets = { name: 'Julon', seed: 'julon', kind: 'sun', mass: 1, starMass: 1, planets: 4 };

describe('the words about a star', () => {
  it('say that a lone star has no planets', () => {
    expect(familyWords(lone)).toBe('no planets');
    expect(arrivalWords(lone, 0)).toBe('A star alone, with no planets');
  });

  it('count the planets, and those with life', () => {
    expect(familyWords(withPlanets)).toMatch(/^\d+ planets?/);
    expect(arrivalWords(withPlanets, 2)).toMatch(/, 2 with life$/);
    expect(arrivalWords(withPlanets, 0)).toMatch(/, no life right now$/);
  });

  it('promise planets on the way only where there are some', () => {
    expect(flightWords(lone, true)).toBe('Flying to Gador');
    expect(flightWords(withPlanets, true)).toMatch(/^Flying to Julon\. Its planets/);
    expect(flightWords(withPlanets, false)).toMatch(/^The planets of Julon/);
  });

  it('call a place a system only where there are planets', () => {
    expect(placeWords(lone, lone)).toBe('Gador');
    expect(placeWords(withPlanets, withPlanets)).toBe('Julon system');
  });

  it('tell what a dead star was, and what it had', () => {
    expect(deathWords(lone, lone)).toBe(
      'Black hole, all that is left of a red supergiant. It never had planets.',
    );
    expect(deathWords(withPlanets, withPlanets)).toMatch(
      /^White dwarf, all that is left of a sun-like star\. \d+ planets?.* once\.$/,
    );
  });

  it('tell whether the player was there', () => {
    const visit = { living: 2 };

    expect(visitWords(lone, { isHere: true, visit })).toBe('You are here');
    expect(visitWords(lone, { isHere: false })).toBe('Nobody has been there');
    expect(visitWords(lone, { isHere: false, visit })).toBe('Visited');
    expect(visitWords(withPlanets, { isHere: false, visit })).toBe('Visited, 2 with life');
  });

  it('speak of the star itself where it has no planets', () => {
    expect([lone, withPlanets].map(backWords)).toEqual(['Back to the star', 'Back to the planets']);
    expect([lone, withPlanets].map(newbornWords)).toEqual(['Newborn star', 'Newborn planets']);
  });
});

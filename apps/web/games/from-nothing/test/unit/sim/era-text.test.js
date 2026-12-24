import { describe, expect, it } from 'vitest';
import { captionsFor } from '../../../src/sim/dawn-story.js';
import { eraText } from '../../../src/sim/era-text.js';

const LATER = 4000;
const system = {
  isOnMap: false,
  showsGalaxy: false,
  isFirstStar: true,
  now: LATER,
  captions: captionsFor({ isFirstStar: true }),
  planet: null,
  starIsDead: false,
  starSwell: 0,
};
const rocky = { kind: 'rock', stage: 0, magma: 0 };

describe('the name of the age on screen', () => {
  it.each([
    ['The life of a galaxy', { isOnMap: true, showsGalaxy: true }],
    ['Stars are being born', { isOnMap: true }],
    ['Galaxies are born', { now: 500 }],
    ['An old star is dying', { now: 500, isFirstStar: false }],
    ['Dust and ash', { now: 900, isFirstStar: false }],
    ['Age of planets', {}],
    ['A star alone', { starIsAlone: true }],
    ['The star is dying', { starSwell: 0.5 }],
    ['After the star', { starIsDead: true }],
    ['Gas giant', { planet: { ...rocky, kind: 'gas' } }],
    ['Molten world', { planet: { ...rocky, magma: 0.9 } }],
    ['Frozen in the dark', { planet: rocky, starIsDead: true }],
    ['Animals', { planet: { ...rocky, stage: 4 } }],
  ])('is "%s"', (text, change) => {
    expect(eraText({ ...system, ...change })).toBe(text);
  });
});

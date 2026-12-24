import { describe, expect, it } from 'vitest';
import { remnantOf, starAt } from '../../../src/sim/climate.js';
import { KINDS, makeStar, planOf } from '../../../src/sim/plan.js';
import { fateOf, isAlone, massOf } from '../../../src/sim/star-fate.js';

const rolling = (...rolls) => ({ next: () => rolls.shift() });
const starOf = (kind) => ({ id: 'one', kind, mass: 1, planets: 5 });
const configOf = (kind) => ({ seed: 'phnom-penh', kind, planets: 0, starMass: massOf(kind, 0.5) });

describe('the fate of a star', () => {
  it('leaves most stars as they are, with their planets', () => {
    const star = starOf('sun');

    expect(fateOf(star, rolling(0.9, 0.5, 0.9))).toBe(star);
  });

  it('leaves some stars with no planets', () => {
    const star = fateOf(starOf('sun'), rolling(0.9, 0.5, 0.1));

    expect(star).toMatchObject({ kind: 'sun', planets: 0 });
    expect(isAlone(star)).toBe(true);
  });

  it.each([
    ['sun', 'red'],
    ['orange', 'red'],
    ['twin', 'red'],
    ['giant', 'hyper'],
  ])('can grow a %s into a %s, always alone', (kind, grown) => {
    const star = fateOf(starOf(kind), rolling(0.01, 0.5, 0.9));
    const [least, most] = KINDS[grown].mass;

    expect(star).toMatchObject({ kind: grown, planets: 0 });
    expect(star.mass).toBeGreaterThan(least);
    expect(star.mass).toBeLessThan(most);
  });
});

describe('a giant star alone', () => {
  it.each(['red', 'hyper'])('has no planets, belts or swelling end when it is %s', (kind) => {
    const { star, bodies, belts } = planOf(configOf(kind));
    const nearItsEnd = starAt(star, star.life * 0.99);

    expect([bodies, belts]).toEqual([[], []]);
    expect(nearItsEnd.size).toBeLessThan(star.size0 * 2);
  });

  it('dwarfs a star like the sun, and the red one is cool while the blue one is hot', () => {
    const [sun, red, hyper] = ['sun', 'red', 'hyper'].map((kind) => makeStar(configOf(kind)));

    expect(red.size0).toBeGreaterThan(sun.size0 * 4);
    expect(hyper.size0).toBeGreaterThan(sun.size0 * 4);
    expect(red.temp0).toBeLessThan(sun.temp0);
    expect(hyper.temp0).toBeGreaterThan(sun.temp0);
  });

  it('leaves a black hole, or a pulsar when a red one is light', () => {
    expect(remnantOf('hyper', 20)).toBe('hole');
    expect(remnantOf('red', 15)).toBe('hole');
    expect(remnantOf('red', 10)).toBe('pulsar');
  });
});

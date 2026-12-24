import { describe, expect, it } from 'vitest';
import {
  allGalaxiesLight,
  distanceAt,
  gasLeft,
  isDawn,
  ownGalaxyLight,
} from '../../../src/view/dawn-timeline.js';

const TIMES = Array.from({ length: 61 }, (_, i) => 200 + i * 10);

describe('the camera of the intro', () => {
  it('only ever comes closer', () => {
    const distances = TIMES.map(distanceAt);

    expect(distances).toEqual(distances.toSorted((one, other) => other - one));
  });

  it('starts outside all the galaxies and ends deep inside one', () => {
    expect(distanceAt(0)).toBe(12);
    expect(distanceAt(500)).toBeCloseTo(8);
    expect(distanceAt(5000)).toBe(0.12);
  });
});

describe('the light of the intro', () => {
  it('shows all galaxies first, then our own, then neither', () => {
    expect(allGalaxiesLight(290)).toBe(0);
    expect(allGalaxiesLight(500)).toBe(1);
    expect(ownGalaxyLight(500)).toBe(0);
    expect(ownGalaxyLight(700)).toBe(1);
    expect(allGalaxiesLight(805) + ownGalaxyLight(805)).toBe(0);
  });

  it('gives the gas up to the galaxies, and has it back for the first star', () => {
    expect(gasLeft(300)).toBe(1);
    expect(gasLeft(500)).toBe(0);
    expect(gasLeft(800)).toBe(1);
  });

  it('is over as the star explodes', () => {
    expect(isDawn(150)).toBe(false);
    expect(isDawn(600)).toBe(true);
    expect(isDawn(820)).toBe(false);
  });
});

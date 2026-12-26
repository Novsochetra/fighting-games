import { describe, expect, it } from 'vitest';
import {
  keeping,
  LATEST,
  placesOf,
} from '../../../../../src/render/scene/clear-water/shoal-places.js';

const SHAPES = [0, 1, 2];
const gapsOf = (xs) => {
  const sorted = [...xs].sort((one, two) => one - two);

  return sorted.slice(1).map((x, i) => x - sorted[i]);
};
const gapsAt = (shape, tick) => gapsOf(placesOf({ shape }).map((place) => keeping(place, tick).x));

describe('the places of the fish in a shoal', () => {
  it('are as many as the shoal counts', () => {
    expect(placesOf({ count: 3 })).toHaveLength(3);
    expect(placesOf({})).toHaveLength(4);
  });

  it('are never evenly spaced, at no moment of its swim', () => {
    for (const shape of SHAPES) {
      for (let tick = 0; tick < 1200; tick += 20) {
        const gaps = gapsAt(shape, tick);
        expect(Math.max(...gaps) - Math.min(...gaps), `${shape} at ${tick}`).toBeGreaterThan(5);
      }
    }
  });

  it('do not stay as wide apart as they were', () => {
    for (const shape of SHAPES) {
      const seen = Array.from({ length: 30 }, (_, i) => gapsAt(shape, i * 20));
      const swings = seen[0].map((_, gap) => {
        const widths = seen.map((gaps) => gaps[gap]);

        return Math.max(...widths) - Math.min(...widths);
      });
      expect(Math.max(...swings), `${shape}`).toBeGreaterThan(4);
    }
  });

  it('turn one after another, the last while the shoal still remembers its way', () => {
    for (const shape of SHAPES) {
      const turns = placesOf({ shape }).map(({ late }) => late);
      expect(new Set(turns).size, `${shape}`).toBe(turns.length);
      expect(Math.max(...turns), `${shape}`).toBeLessThanOrEqual(LATEST);
    }
  });
});

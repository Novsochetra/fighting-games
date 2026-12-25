import { describe, expect, it } from 'vitest';
import { digMouths } from '../../../../src/land/cave/openings.js';
import { apart, size } from '../../../../src/land/vectors.js';
import { Rng } from '../../../../src/sim/core.js';
import { TOP, siteOn } from '../../../support/cave-site.js';

const cliffAt = (far) => (far < 60 ? 0 : -Math.min(40, (far - 60) * 4) - (far - 60) * 0.1);
const hill = siteOn((x, y) => cliffAt(Math.hypot(x, y)));
const rooms = [{ x: 0, y: 0, wide: 30, tall: 16, high: -30, floor: 8 }];
const dig = (seaAboveTop) => digMouths(hill, { rooms, random: new Rng(2, 1), seaAboveTop });

describe('the mouths of a cave', () => {
  it('open at the foot of a cliff, well apart', () => {
    const spots = dig(-300).map(({ opening }) => opening.at);
    expect(spots).toHaveLength(3);
    spots.forEach((at, i) => {
      expect(size(at)).toBeLessThan(TOP - 25);
      spots.slice(i + 1).forEach((other) => expect(apart(at, other)).toBeGreaterThan(45));
    });
  });

  it('are never under the sea', () => {
    expect(dig(-30)).toEqual([]);
  });
});

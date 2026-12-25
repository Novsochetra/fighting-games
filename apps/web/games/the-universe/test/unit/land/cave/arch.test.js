import { describe, expect, it } from 'vitest';
import { digArch } from '../../../../src/land/cave/arch.js';
import { dot } from '../../../../src/land/vectors.js';
import { Rng } from '../../../../src/sim/core.js';
import { siteOn, straightRoad } from '../../../support/cave-site.js';

const fall = (metres) => -Math.max(0, metres - 8) * 1.2;
const ridge = siteOn((_x, y) => fall(Math.abs(y)));
const LOW_SEA = -300;
const dig = ({ site = ridge, rooms = [], seaAboveTop = LOW_SEA } = {}) =>
  digArch(site, straightRoad, { random: new Rng(4, 1), rooms, seaAboveTop });

describe('an arch through a ridge', () => {
  it('goes in on one side and out on the other', () => {
    const { tubes, openings } = dig();
    expect(tubes).toHaveLength(2);
    expect(openings.map(({ kind }) => kind)).toEqual(['arch', 'arch']);
    expect(dot(openings[0].out, openings[1].out)).toBeLessThan(-0.9);
  });

  it('is not dug into a room', () => {
    expect(dig({ rooms: [{ x: 85, y: 0, wide: 40 }] })).toBeNull();
  });

  it('is not dug where the sea would fill it', () => {
    expect(dig({ seaAboveTop: -5 })).toBeNull();
  });

  it('is not dug where one side has no way out', () => {
    expect(dig({ site: siteOn((_x, y) => fall(y)) })).toBeNull();
  });
});

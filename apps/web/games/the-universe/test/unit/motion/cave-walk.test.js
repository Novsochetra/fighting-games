import { describe, expect, it } from 'vitest';
import { stepByWalls, underRoof } from '../../../src/motion/cave-walk.js';

const FROM = [0, 0, 0];
const spaceOf = ({ insides = [FROM], beside = null, left = -1 }) => ({
  isInside: (at) => insides.includes(at),
  besideWalls: (at) => beside ?? at,
  openness: () => left,
});

describe('a step in a cave', () => {
  const to = [1, 0, 0];

  it('is left as it is under the open sky', () => {
    expect(stepByWalls(spaceOf({ insides: [], beside: [9, 9, 9] }), { from: FROM, to })).toBe(to);
  });

  it('slides along a wall', () => {
    const beside = [0.6, 0.3, 0];
    expect(stepByWalls(spaceOf({ beside }), { from: FROM, to })).toBe(beside);
  });

  it('is taken back where the wall leaves no room', () => {
    expect(stepByWalls(spaceOf({ left: 0.2 }), { from: FROM, to })).toBe(FROM);
  });
});

describe('a head under a roof', () => {
  it('moves freely below it', () => {
    expect(underRoof({ radius: 10, rise: 3 }, { roof: 12, ground: 8 })).toEqual({
      radius: 10,
      rise: 3,
    });
  });

  it('stops at it and falls back', () => {
    const roof = { roof: 12, ground: 8 };
    expect(underRoof({ radius: 13, rise: 3 }, roof)).toEqual({ radius: 12, rise: 0 });
    expect(underRoof({ radius: 13, rise: -2 }, roof)).toEqual({ radius: 12, rise: -2 });
  });

  it('is never pushed into the ground by a roof lower than itself', () => {
    expect(underRoof({ radius: 13, rise: 0 }, { roof: 7, ground: 8 }).radius).toBe(8);
  });
});

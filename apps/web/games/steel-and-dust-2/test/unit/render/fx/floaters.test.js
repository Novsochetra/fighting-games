import { describe, expect, it } from 'vitest';
import { heightOf, isBlinkedOut, scaleOf } from '../../../../src/render/fx/floaters.js';

describe('a number over a fighter', () => {
  it('pops in high and big, and rises until it hangs still', () => {
    expect(heightOf({ y: 100, time: 0 })).toBe(97);
    expect(scaleOf({ time: 0 })).toBe(2);
    expect(scaleOf({ time: 3 })).toBe(1);
    expect(heightOf({ y: 100, time: 14 })).toBeCloseTo(91.6);
    expect(heightOf({ y: 100, time: 40 })).toBe(heightOf({ y: 100, time: 14 }));
  });

  // rise and pop summed first gave 14.5, a row lower for a frame than on the roads played before
  it('stands on the same row as ever where the two would meet between rows', () => {
    expect(Math.round(heightOf({ y: 17.5, time: 1 }))).toBe(14);
  });

  it('blinks before it goes, a word later than a number', () => {
    expect(isBlinkedOut({ time: 35 })).toBe(true);
    expect(isBlinkedOut({ time: 35, big: true })).toBe(false);
  });
});

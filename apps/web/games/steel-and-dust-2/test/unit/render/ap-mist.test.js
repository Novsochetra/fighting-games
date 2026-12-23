import { describe, expect, it } from 'vitest';
import { laidAt } from '../../../src/render/fx/ap-mist.js';

const COURT = 384;

describe('the mist of the second half', () => {
  it.each([512, 200, 384])('covers the court however far it has slid, %i wide', (wide) => {
    for (const slid of [0, 0.4, 37.5, -37.5, 511.7, 5000, -5000]) {
      const places = laidAt(slid, wide, COURT);
      expect(places[0], `slid ${slid}`).toBeLessThanOrEqual(0);
      expect(places.at(-1) + wide, `slid ${slid}`).toBeGreaterThanOrEqual(COURT);
      places.slice(1).forEach((x, i) => expect(x - places[i]).toBe(wide));
    }
  });

  it('slides a whole pixel at a time', () => {
    expect(laidAt(10.4, 512, COURT)).toEqual([-502, 10]);
    expect(laidAt(-10.4, 512, COURT)).toEqual([-10]);
  });
});

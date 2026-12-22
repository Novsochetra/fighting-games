import { describe, expect, it } from 'vitest';
import { lightLeft } from '../../../../src/render/ride/open-day.js';

describe('what is left of a light on a ride up into the open day', () => {
  it('pales between the two shares of the ride it is given, and is out after them', () => {
    const shares = [0, 0.5, 0.75, 1, 1.2].map((progress) => lightLeft([0.5, 1], progress));

    expect(shares).toEqual([1, 1, 0.5, 0, 0]);
  });

  it('is all of it on a ride that has no such day over it', () => {
    expect(lightLeft(undefined, 0.9)).toBe(1);
  });
});

import { describe, expect, it } from 'vitest';
import { shadeOfRiders } from '../../../../src/render/ride/ride-shade.js';

const TRAVEL = 400;
const FLOOR = 150;
// the heroes ride level with the floor they land on, so what is left of the way is how high they are
const ride = {
  from: { floor: FLOOR },
  to: { floor: FLOOR },
  kind: 'fall',
  time: 0,
  brace: 0,
  length: 100,
};
const shadeWith = (left, art = { shadeFrom: 24 }) =>
  shadeOfRiders(ride, art, { scroll: TRAVEL - left, travel: TRAVEL });

describe('the ground shadow of the heroes on a ride', () => {
  it('is whole on every ride that does not ask', () => {
    expect(shadeWith(200, {})).toBe(1);
    expect(shadeWith(200, null)).toBe(1);
  });

  it('is there as long as the floor under them holds', () => {
    expect(shadeWith(TRAVEL)).toBe(1);
  });

  it('is gone in the open air and comes in over the last rows above the floor ahead', () => {
    expect(shadeWith(200)).toBe(0);
    expect(shadeWith(24)).toBe(0);
    expect(shadeWith(12)).toBe(0.5);
    expect(shadeWith(0)).toBe(1);
  });
});

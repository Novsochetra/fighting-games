import { describe, expect, it } from 'vitest';
import { liftOn, offSteps, startOf } from '../../../../../src/sim/brains/player/doorway-steps.js';

// steps climbing 12 high from the road at x 100 to a porch at x 140
const UP = { steps: { foot: 100, head: 140, rise: 12 } };
// the same building turned round: its porch on the left, its steps coming down to the road at 140
const DOWN = { steps: { foot: 140, head: 100, rise: 12 } };

describe("a door's steps", () => {
  it('lift the hero by how far up them it is, from none on the road to all on the porch', () => {
    expect([90, 100, 110, 120, 140, 170].map((x) => liftOn(UP, x))).toEqual([0, 0, 3, 6, 12, 12]);
  });

  it('lift it the same way coming down a turned-round door', () => {
    expect([170, 140, 130, 120, 100, 80].map((x) => liftOn(DOWN, x))).toEqual([0, 0, 3, 6, 12, 12]);
  });

  it('lift nothing at a doorway with no steps', () => {
    expect(liftOn({ left: 100, right: 120 }, 110)).toBe(0);
    expect(liftOn(null, 110)).toBe(0);
  });

  it('hand the controls back only once the hero is down off them', () => {
    expect(offSteps(DOWN, 60)).toBe(144);
    expect(offSteps(DOWN, 200)).toBe(200);
    expect(offSteps(null, 60)).toBe(60);
  });
});

describe("the start of the hero's way through a doorway", () => {
  it("is a few steps short of a wide door's middle", () => {
    expect(startOf({ dark: true, left: 100, right: 130 })).toBe(110.5);
  });

  it("is a narrow door's own edge, never short of it", () => {
    expect(startOf({ dark: true, left: 100, right: 107 })).toBe(100);
  });

  it("is a jump short of a fence's gap", () => {
    expect(startOf({ dark: false, left: 100, right: 130 })).toBe(58);
  });
});

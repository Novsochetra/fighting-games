import { describe, expect, it } from 'vitest';
import { caveChase, grownTo } from '../../../src/motion/cave-chase.js';

const spaceWithWallAt = (far) => ({
  reachAlong: (_from, _way, { most }) => Math.min(most, far),
  abovePool: (_eyes, at) => at,
});
const PLACES = { eyes: [0, 0, 0], wanted: [0, 0, 10], aim: [0, -1, 0] };

describe('the room of a camera', () => {
  it('shrinks at once and grows back slowly', () => {
    expect(grownTo(3, 8, 0.1)).toBe(3);
    expect(grownTo(8, 3, 0.1)).toBeCloseTo(3.1, 9);
    expect(grownTo(8, null, 0.1)).toBe(8);
  });
});

describe('the camera in a cave', () => {
  it('stands where it wants to with room behind it', () => {
    const { at, look, isClose } = caveChase(spaceWithWallAt(50), PLACES, { room: null, dt: 0.1 });
    expect(at).toEqual([0, 0, 10]);
    expect(look).toEqual(PLACES.aim);
    expect(isClose).toBe(false);
  });

  it('comes in before a wall', () => {
    const { at, room } = caveChase(spaceWithWallAt(5), PLACES, { room: 10, dt: 0.1 });
    expect(at[2]).toBe(5);
    expect(room).toBe(5);
  });

  it('looks ahead over the shoulder once it is close', () => {
    const { at, look, isClose } = caveChase(spaceWithWallAt(0), PLACES, { room: 1, dt: 0.1 });
    expect(at[2]).toBe(0.25);
    expect(look[2]).toBe(-2);
    expect(isClose).toBe(true);
  });
});

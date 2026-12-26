import { describe, expect, it } from 'vitest';
import { LIMB } from '../../../../../src/data/gallop-fight.js';
import { limbBirdAt } from '../../../../../src/render/scene/gallop/limb-birds.js';

const [bird] = LIMB.egrets.birds;
const TREE = 500;

describe('the egrets on the drowned tree', () => {
  it('stand on its boughs till it is cried', () => {
    const at = limbBirdAt(bird, { x: TREE, since: 0 });

    expect(at).toEqual({ frame: 0, x: TREE + bird.along, y: LIMB.y - bird.up });
  });

  it('crouch, then go up and on over the raft before it', () => {
    const { crouches } = LIMB.egrets;
    const flights = [1, 15, 30].map((later) =>
      limbBirdAt(bird, { x: TREE, since: bird.waits + crouches + later }),
    );

    expect(limbBirdAt(bird, { x: TREE, since: bird.waits + 1 }).frame).toBe(1);
    flights.reduce((before, at) => {
      expect(at.x).toBeLessThan(before.x);
      expect(at.y).toBeLessThan(before.y);

      return at;
    });
    expect(flights[0].frame).toBeGreaterThan(1);
  });
});

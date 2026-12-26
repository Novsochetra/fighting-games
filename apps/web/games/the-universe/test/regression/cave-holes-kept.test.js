import { describe, expect, it } from 'vitest';
import { buildCave, landOf } from '../../src/land/cave/build.js';
import { caveSpace } from '../../src/land/cave/field.js';
import { CaveSpace } from '../../src/land/cave/space.js';
import { caveHubs } from '../../src/land/ridge/roads.js';
import { along, scale, unit } from '../../src/land/vectors.js';
import { ridgeWorld } from '../support/ridge-world.js';

const world = ridgeWorld();
const { land } = landOf(world);
const plans = caveHubs(world.ridges)
  .slice(0, 3)
  .map((hub) => buildCave({ ...world, hub }).plan);
const STEP = 1.5;
const REACH = 24;

function groundRound({ at }) {
  const up = unit(at);
  const east = unit([up[2], 0, -up[0]]);
  const north = [
    up[1] * east[2] - up[2] * east[1],
    up[2] * east[0] - up[0] * east[2],
    up[0] * east[1] - up[1] * east[0],
  ];
  const spots = [];
  for (let x = -REACH; x <= REACH; x += STEP) {
    for (let y = -REACH; y <= REACH; y += STEP) {
      spots.push(unit(along(along(at, east, x), north, y)));
    }
  }

  return spots;
}

// a tree stood over a cave's mouth if the quick look passed over a hole
describe('the quick look for a hole in the land', () => {
  it('misses none that the shape of the cave has', () => {
    let holes = 0;
    for (const plan of plans) {
      const space = new CaveSpace([plan], land);
      for (const up of plan.openings.flatMap(groundRound)) {
        const isOpen = caveSpace(plan, scale(up, land(up) - 0.4)) < 0;
        holes += isOpen;
        expect(space.isHole(up)).toBe(isOpen);
        expect(space.isHole(up, land(up))).toBe(isOpen);
      }
    }

    expect(holes).toBeGreaterThan(20);
  });
});

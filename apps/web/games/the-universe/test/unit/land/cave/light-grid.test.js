import { describe, expect, it } from 'vitest';
import { openNodes } from '../../../../src/land/cave/air-nodes.js';
import { gridOf } from '../../../../src/land/cave/grid.js';
import { lightAt } from '../../../../src/land/cave/light-at.js';
import { CHANNELS, TOWARD } from '../../../../src/land/cave/light-channels.js';
import { lightCave } from '../../../../src/land/cave/light-grid.js';
import { size } from '../../../../src/land/vectors.js';

const UP = [0, 1, 0];
const tube = (from, way) => ({
  from,
  way,
  up: UP,
  longSquared: size(way) ** 2,
  wide: 6,
  wideEnd: 6,
  floor: 0.5,
});
const plan = {
  noise: 3,
  up: UP,
  middle: [0, 0, 0],
  reach: 80,
  rooms: [{ at: [0, 0, 0], up: UP, wide: 16, tall: 12, floor: 6 }],
  tubes: [tube([0, 0, 0], [36, 0, 0]), tube([36, 0, 0], [0, 0, 40])],
  columns: [],
  openings: [{ at: [0, 11, 0], out: UP, wide: 6 }],
};
const grid = gridOf(plan);
const lit = lightCave(plan, grid, []);
const lightIn = (at) => lightAt(lit, grid.from(at));

describe('the light in a cave', () => {
  it('is full of sky under a hole in the roof', () => {
    const [sky, , , , seen] = lightIn([0, 4, 0]);
    expect(sky).toBeGreaterThan(0.3);
    expect(seen).toBeGreaterThan(0.8);
  });

  it('goes on round a corner, weaker the farther in', () => {
    const deeper = [12, 20, 28].map((deep) => lightIn([36, 0, deep]));
    deeper.forEach(([, , , , seen]) => expect(seen).toBeLessThan(0.05));
    const skies = deeper.map(([sky]) => sky);
    expect(skies[2]).toBeGreaterThan(0);
    expect(skies[1]).toBeGreaterThan(skies[2]);
    expect(skies[0]).toBeGreaterThan(skies[1]);
  });

  it('tells a dim place the way back to the light', () => {
    const [back] = lightIn([26, 0, 0]).slice(TOWARD);
    expect(back).toBeLessThan(-0.5);
  });

  it('soaks into the rock beside the air, so a wall is not dark', () => {
    const rock = openNodes(plan, grid).nodes.flatMap(({ isAir }, node) => (isAir ? [] : [node]));
    const isLit = (node) => lit.light[node * CHANNELS] > 0;
    expect(rock.length).toBeGreaterThan(50);
    expect(rock.filter(isLit).length / rock.length).toBeGreaterThan(0.9);
  });
});

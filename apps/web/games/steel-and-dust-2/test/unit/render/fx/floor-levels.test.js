import { describe, expect, it } from 'vitest';
import { floorLevels } from '../../../../src/render/fx/floor-levels.js';

// Bug: Krut's shadow ran level over the step of his court, half of it in the air.
describe('the levels a shadow lies on', () => {
  it('are one on a level floor and two over a step', () => {
    expect(floorLevels(() => 184, { from: 10, to: 20, near: 184 })).toEqual([
      { from: 10, to: 20, y: 184 },
    ]);
    const step = (x) => (x < 15 ? 184 : 176);
    expect(floorLevels(step, { from: 10, to: 20, near: 184 })).toEqual([
      { from: 10, to: 15, y: 184 },
      { from: 15, to: 20, y: 176 },
    ]);
  });

  it('end at an edge', () => {
    const edge = (x) => (x < 15 ? 184 : 240);
    expect(floorLevels(edge, { from: 10, to: 20, near: 184 })).toEqual([
      { from: 10, to: 15, y: 184 },
    ]);
  });
});

import { describe, expect, it } from 'vitest';
import { paintedHollows } from '../../../src/data/missions/specs/24-beng-mealea-grid.js';

describe('the hollows of a painted road', () => {
  it('run from each floor to the next one, each at its own rise, and the last to the end of the painting', () => {
    const floors = [
      [-4, 16],
      [0, 0],
      [3, 48],
    ];

    expect(paintedHollows(floors, 20)).toEqual([
      [-4, 0, 16],
      [0, 3, 0],
      [3, 20, 48],
    ]);
  });
});

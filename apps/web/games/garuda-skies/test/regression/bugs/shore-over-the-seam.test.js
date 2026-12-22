import { expect, it, vi } from 'vitest';
import { CELL, GRID } from '../../../src/config.js';
import { shoreDistance } from '../../../src/worldgen/shore.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

// The seabed took a step where the map repeats: a coast more than 90 rows past the seam was seen
// from one side of it only.
it('knows a far coast on both sides of the seam between north and south', () => {
  const ground = new Float32Array(GRID * GRID).fill(-1);
  ground.fill(1, 100 * GRID, 120 * GRID);
  const distance = shoreDistance(ground);

  expect(distance[500]).toBeCloseTo(-99.5 * CELL, 1);
  expect(distance[(GRID - 1) * GRID + 500]).toBeCloseTo(-100.5 * CELL, 1);
});

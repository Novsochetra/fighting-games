import { beforeAll, describe, expect, it, vi } from 'vitest';
import { CELL, GRID } from '../../../src/config.js';
import { shore, shoreDistance } from '../../../src/worldgen/shore.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

const FARTHEST = 900;
const WEST = 20;
const EAST = 60;
const NORTH = 1200;
const SOUTH = 1240;

function crossedLand() {
  const ground = new Float32Array(GRID * GRID).fill(-5);

  for (let y = 0; y < GRID; y++) {
    const row = y * GRID;
    if (y >= NORTH && y < SOUTH) {
      ground.fill(5, row, row + GRID);
    } else {
      ground.fill(5, row + WEST, row + EAST);
    }
  }

  return ground;
}

describe('the distance to the coast', () => {
  let distance;

  const at = (x, y) => distance[y * GRID + x];

  beforeAll(() => {
    distance = shoreDistance(crossedLand());
  });

  it('is above zero on land and below zero on water', () => {
    expect(at(40, 500)).toBeGreaterThan(0);
    expect(at(80, 500)).toBeLessThan(0);
    expect(at(1000, 1220)).toBeGreaterThan(0);
  });

  it('grows cell by cell away from a straight coast', () => {
    expect(at(WEST, 500)).toBeCloseTo(CELL / 2, 4);
    expect(at(WEST - 1, 500)).toBeCloseTo(-CELL / 2, 4);
    expect(at(EAST + 30, 500)).toBeCloseTo(-30.5 * CELL, 2);
    expect(at(1000, NORTH - 11)).toBeCloseTo(-10.5 * CELL, 2);
  });

  it('reaches across the seam, to water on the far side of the map', () => {
    const across = -(WEST - 0.5 + 8) * CELL;

    expect(Math.abs(at(GRID - 8, 500) - across)).toBeLessThan(CELL);
  });

  it('stops counting far from any coast', () => {
    expect(at(1000, 500)).toBe(-FARTHEST);
    expect(distance.every((metres) => Math.abs(metres) <= FARTHEST)).toBe(true);
  });
});

describe('the shore of a world', () => {
  it('reshapes land by its coast and water by its seabed, both by the distance', () => {
    const ground = crossedLand();
    const recipe = {
      coast: ({ distance }) => distance * 2,
      seabed: ({ distance }) => distance * 3,
    };
    const { ground: shaped, shoreline } = shore({ recipe, ground });

    expect(shaped).toBe(ground);
    expect(shaped[500 * GRID + WEST]).toBeCloseTo(shoreline[500 * GRID + WEST] * 2, 3);
    expect(shaped[500 * GRID]).toBeCloseTo(shoreline[500 * GRID] * 3, 3);
  });
});

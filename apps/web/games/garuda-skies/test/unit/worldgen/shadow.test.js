import { beforeAll, describe, expect, it, vi } from 'vitest';
import { GRID } from '../../../src/config.js';
import { openness, sweepShadow } from '../../../src/worldgen/shadow.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

const SIZE = 64;
const TALL = 8;

const wallAt = (column) => {
  const surface = new Float32Array(SIZE * SIZE);
  for (let y = 0; y < SIZE; y++) {
    surface[y * SIZE + column] = TALL;
  }

  return surface;
};

const sweep = (surface, sun) => sweepShadow({ surface, size: SIZE, cell: 1, sun, soft: 0.01 });

const shadedIn = (light, y) =>
  Array.from({ length: SIZE }, (_, x) => x).filter((x) => light[y * SIZE + x] === 0);

const columns = (from, upto) => Array.from({ length: upto - from }, (_, i) => from + i);

describe('the shadow sweep', () => {
  it('leaves flat land lit all over', () => {
    const light = sweep(new Float32Array(SIZE * SIZE), { x: 1, y: 0.5, z: 0 });

    expect(light.every((value) => value === 255)).toBe(true);
  });

  it('throws a wall’s shadow away from the sun', () => {
    const fromEast = sweep(wallAt(30), { x: 1, y: 0.5, z: 0 });
    const fromWest = sweep(wallAt(30), { x: -1, y: 0.5, z: 0 });

    expect(shadedIn(fromEast, 9)).toEqual(columns(15, 30));
    expect(shadedIn(fromWest, 9)).toEqual(columns(31, 46));
  });

  it('throws it longer as the sun sinks', () => {
    const light = sweep(wallAt(40), { x: 1, y: 0.25, z: 0 });

    expect(shadedIn(light, 0)).toEqual(columns(9, 40));
  });

  it('carries a shadow across the edge of the map', () => {
    const light = sweep(wallAt(3), { x: 1, y: 0.5, z: 0 });

    expect(shadedIn(light, 0)).toEqual([0, 1, 2, ...columns(SIZE - 12, SIZE)]);
  });

  it('leans the shadow along the other axis with a sun that stands aslant', () => {
    const surface = new Float32Array(SIZE * SIZE);
    surface[20 * SIZE + 20] = TALL;
    const light = sweep(surface, { x: 1, y: 0.5, z: 1 });

    expect(light[19 * SIZE + 19]).toBe(0);
    expect(light[15 * SIZE + 15]).toBe(0);
    expect(light[21 * SIZE + 21]).toBe(255);
    expect(light[19 * SIZE + 21]).toBe(255);
  });
});

describe('how much sky each cell sees', () => {
  const PIT = 500 * GRID + 500;
  const PEAK = 1500 * GRID + 1500;
  const FLAT = 1000 * GRID + 100;

  let open;

  beforeAll(() => {
    const surface = new Float32Array(GRID * GRID);
    surface[PIT] = -100;
    surface[PEAK] = 100;
    ({ open } = openness({ surface }));
  });

  it('dims a pit and brightens a peak beside flat ground', () => {
    expect(open[FLAT]).toBe(Math.floor(255 * 0.72));
    expect(open[PIT]).toBeLessThan(open[FLAT]);
    expect(open[PEAK]).toBeGreaterThan(open[FLAT]);
  });

  it('keeps even the deepest pit and the sharpest peak in range', () => {
    expect(open[PIT]).toBe(Math.floor(255 * 0.3));
    expect(open[PEAK]).toBe(255);
  });
});

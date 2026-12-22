import { describe, expect, it } from 'vitest';
import { COARSE_GRID, GRID } from '../../../src/config.js';
import { relief } from '../../../src/worldgen/relief.js';

const PER_COARSE = GRID / COARSE_GRID;

const landOf = (heightAt) =>
  Float32Array.from({ length: COARSE_GRID * COARSE_GRID }, (_, i) =>
    heightAt(i % COARSE_GRID, Math.floor(i / COARSE_GRID)),
  );

const plain = { detail: ({ height }) => height };

const rise = (land, from, upto, recipe = plain) => relief({ recipe, land, from, upto }).ground;

describe('the land stretched over the full grid', () => {
  it('keeps flat land flat', () => {
    const level = landOf(() => 75);
    const ground = rise(level, 10, 13);

    expect(ground).toHaveLength(3 * GRID);
    expect(ground.every((height) => Math.abs(height - 75) < 0.001)).toBe(true);
  });

  it('keeps an even slope even', () => {
    const slope = landOf((x, y) => x + y * 10);
    const ground = rise(slope, 400, 402);

    for (const x of [40, 41, 42, 43, 1000]) {
      expect(ground[x]).toBeCloseTo(x / PER_COARSE + (400 / PER_COARSE) * 10, 2);
    }
  });

  it('runs smoothly across both edges of the map', () => {
    const land = landOf((x) => Math.cos((x / COARSE_GRID) * Math.PI * 2) * 100);
    const ground = rise(land, 0, 1);

    expect(Math.abs(ground[0] - ground[GRID - 1])).toBeLessThan(0.01);
    expect(rise(land, GRID, GRID + 1)).toEqual(ground);
  });

  it('adds the world’s detail at each cell’s own place on the map', () => {
    const detail = ({ mapX, mapY, height }) => height + mapX * GRID + mapY * GRID * 10000;
    const level = landOf(() => 0);
    const ground = rise(level, 3, 5, { detail });

    expect(ground[7]).toBeCloseTo(30007, 2);
    expect(ground[GRID + 9]).toBeCloseTo(40009, 2);
  });
});

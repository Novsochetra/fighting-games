import { describe, expect, it, vi } from 'vitest';
import { GRID } from '../../../src/config.js';
import { forest } from '../../../src/worldgen/forest.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

const MARGIN = 20;
const TALL = 20;
const SPECIES = 3;

const woods = (shape) => ({
  tree: ({ height, random }) =>
    height >= 0 && { species: SPECIES, shape, radius: 2 + random() * 2.8, tall: TALL },
});

const grow = (from, upto, recipe = woods('dome')) => {
  const length = (upto - from + MARGIN * 2) * GRID;
  const ground = new Float32Array(length);
  const shoreline = new Float32Array(length).fill(50);

  return forest({ recipe, ground, shoreline, from, upto, margin: MARGIN });
};

describe('the forest of a strip', () => {
  const whole = grow(100, 124);

  it('grows crowns no taller than their trees, each marked with its species', () => {
    const planted = [...whole.crown.keys()].filter((index) => whole.crown[index] > 0);

    expect(whole.crown).toHaveLength(24 * GRID);
    expect(planted.length).toBeGreaterThan(GRID);
    expect(whole.crown.every((height) => height >= 0 && height <= TALL)).toBe(true);
    expect(planted.every((index) => whole.kinds[index] >> 4 === SPECIES)).toBe(true);
  });

  it('grows the same from the same land', () => {
    expect(grow(100, 124)).toEqual(whole);
  });

  it('meets the strip beside it without a seam', () => {
    const top = grow(100, 111);
    const bottom = grow(111, 124);

    expect(Float32Array.from([...top.crown, ...bottom.crown])).toEqual(whole.crown);
    expect(Uint8Array.from([...top.kinds, ...bottom.kinds])).toEqual(whole.kinds);
  });

  it('carries on across the edge of the map', () => {
    const first = grow(0, 12);
    const again = grow(GRID, GRID + 12);
    const furthestOff = Math.max(
      ...first.crown.map((height, index) => Math.abs(height - again.crown[index])),
    );

    expect(furthestOff).toBeLessThan(0.001);
    expect(again.kinds).toEqual(first.kinds);
  });

  it('plants nothing where the world says no tree stands', () => {
    const { crown, kinds } = grow(100, 112, { tree: () => null });

    expect(crown.every((height) => height === 0)).toBe(true);
    expect(kinds.every((kind) => kind === 0)).toBe(true);
  });

  it('shapes a flat crown in two steps, and a cone to a point', () => {
    const flat = grow(100, 112, woods('flat')).crown;
    const cone = grow(100, 112, woods('cone')).crown;
    const flatHeights = new Set(flat);

    expect([...flatHeights].sort((low, high) => low - high)).toEqual([0, Math.fround(11), TALL]);
    expect(cone.every((height) => height === 0 || height >= Math.fround(TALL * 0.15))).toBe(true);
    expect(new Set(cone).size).toBeGreaterThan(20);
  });
});

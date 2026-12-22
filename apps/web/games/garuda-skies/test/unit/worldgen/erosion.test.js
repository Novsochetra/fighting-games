import { describe, expect, it, vi } from 'vitest';
import { COARSE_GRID } from '../../../src/config.js';
import { erode } from '../../../src/worldgen/erosion.js';
import { noise } from '../../../src/worldgen/noise.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

const DROPLETS = 1500;

const hills = () =>
  Float32Array.from({ length: COARSE_GRID * COARSE_GRID }, (_, i) => {
    const x = ((i % COARSE_GRID) / COARSE_GRID) * 8;
    const y = (Math.floor(i / COARSE_GRID) / COARSE_GRID) * 8;

    return 200 + noise(x, y, 8, 5) * 150;
  });

const rain = (land, droplets = DROPLETS) => erode({ recipe: { droplets }, land }).land;
const total = (land) => land.reduce((sum, height) => sum + height, 0);

describe('the rain that wears the land down', () => {
  const before = hills();
  const after = rain(before.slice());

  it('wears the same land the same way', () => {
    expect(rain(before.slice())).toEqual(after);
  });

  it('moves soil about, and adds none', () => {
    const moved = after.filter((height, index) => height !== before[index]);

    expect(moved.length).toBeGreaterThan(DROPLETS);
    expect(total(after)).toBeLessThanOrEqual(total(before) + 1);
    expect(total(after)).toBeGreaterThan(total(before) * 0.99);
    expect(after.every(Number.isFinite)).toBe(true);
  });

  it('leaves flat ground flat', () => {
    const land = rain(new Float32Array(COARSE_GRID * COARSE_GRID).fill(80), 200);

    expect(land.every((height) => height === 80)).toBe(true);
  });

  it('leaves the deep sea floor alone', () => {
    const floor = hills().map((height) => height - 600);

    expect(rain(floor.slice(), 200)).toEqual(floor);
  });
});

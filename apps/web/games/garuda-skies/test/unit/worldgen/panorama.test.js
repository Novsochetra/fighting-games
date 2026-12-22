import { describe, expect, it, vi } from 'vitest';
import { PANORAMA_HEIGHT, PANORAMA_WIDTH, panorama } from '../../../src/worldgen/panorama.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

const recipe = { banks: { count: 9, tall: 62 }, sun: { x: 0.6, y: 0.5, z: 0.6 } };

const { pixels } = panorama({ recipe });

const coverAt = (x, y) => pixels[(y * PANORAMA_WIDTH + x) * 2];
const shadeAt = (x, y) => pixels[(y * PANORAMA_WIDTH + x) * 2 + 1];
const rows = Array.from({ length: PANORAMA_HEIGHT }, (_, y) => y);

describe('the clouds painted round the horizon', () => {
  it('are the same every time, so all pilots see one sky', () => {
    expect(panorama({ recipe }).pixels).toEqual(pixels);
  });

  it('covers a pixel wholly or not at all, and shades only what it covers', () => {
    const covers = pixels.filter((_, i) => i % 2 === 0);
    const isStray = pixels.some((shade, i) => i % 2 === 1 && shade > 0 && pixels[i - 1] === 0);

    expect(pixels).toHaveLength(PANORAMA_WIDTH * PANORAMA_HEIGHT * 2);
    expect(new Set(covers)).toEqual(new Set([0, 255]));
    expect(isStray).toBe(false);
  });

  it('wraps a bank round the seam behind the pilot', () => {
    const wrapped = rows.filter((y) => coverAt(0, y) && coverAt(PANORAMA_WIDTH - 1, y));
    const stepped = wrapped.filter(
      (y) => Math.abs(shadeAt(0, y) - shadeAt(PANORAMA_WIDTH - 1, y)) < 40,
    );

    expect(wrapped.length).toBeGreaterThan(10);
    expect(stepped.length).toBeGreaterThan(wrapped.length * 0.8);
  });

  it('keeps the top of the sky clear', () => {
    const top = pixels.slice((PANORAMA_HEIGHT - 8) * PANORAMA_WIDTH * 2);

    expect(top.every((value) => value === 0)).toBe(true);
  });
});

import { describe, expect, it, vi } from 'vitest';
import { GRAIN_SIZE } from '../../../src/config.js';
import { grain } from '../../../src/worldgen/grain.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

const { pixels } = grain();

const valueAt = (x, y, channel) => pixels[(y * GRAIN_SIZE + x) * 4 + channel];

const biggestStep = (channel, pairs) =>
  Math.max(
    ...pairs.map(([first, second]) =>
      Math.abs(valueAt(...first, channel) - valueAt(...second, channel)),
    ),
  );

const lines = Array.from({ length: GRAIN_SIZE }, (_, i) => i);
const inside = lines.slice(0, -1);

describe('the grain laid over the land', () => {
  it('is the same every time', () => {
    expect(grain().pixels).toEqual(pixels);
  });

  it.each([0, 1, 2])('tiles without a seam in channel %i', (channel) => {
    const within = biggestStep(
      channel,
      lines.flatMap((line) =>
        inside.map((i) => [
          [i, line],
          [i + 1, line],
        ]),
      ),
    );
    const across = biggestStep(
      channel,
      lines.flatMap((line) => [
        [
          [GRAIN_SIZE - 1, line],
          [0, line],
        ],
        [
          [line, GRAIN_SIZE - 1],
          [line, 0],
        ],
      ]),
    );

    expect(within).toBeGreaterThan(0);
    expect(across).toBeLessThanOrEqual(within * 1.2);
  });

  it('keeps its smooth channels about the middle grey', () => {
    for (const channel of [0, 1, 2]) {
      const sum = pixels.reduce(
        (total, value, i) => (i % 4 === channel ? total + value : total),
        0,
      );

      expect(sum / GRAIN_SIZE ** 2).toBeGreaterThan(108);
      expect(sum / GRAIN_SIZE ** 2).toBeLessThan(148);
    }
  });
});

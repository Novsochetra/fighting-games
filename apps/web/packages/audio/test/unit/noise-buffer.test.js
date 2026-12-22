import { describe, expect, it } from 'vitest';
import { noiseBuffer } from '../../src/noise-buffer.js';

function fakeContext(sampleRate) {
  return {
    sampleRate,

    createBuffer(channels, length, rate) {
      const samples = new Float32Array(length);

      return { channels, length, sampleRate: rate, getChannelData: () => samples };
    },
  };
}

describe('the buffer of noise', () => {
  it.each([
    [1, 8000],
    [2, 16000],
  ])('is one channel, %i s long at the context’s own rate', (seconds, length) => {
    const buffer = noiseBuffer(fakeContext(8000), seconds);

    expect(buffer).toMatchObject({ channels: 1, length, sampleRate: 8000 });
  });

  it('holds whole samples only', () => {
    expect(noiseBuffer(fakeContext(11025), 0.5).length).toBe(5512);
  });

  it('swings both ways and stays in range', () => {
    const samples = noiseBuffer(fakeContext(8000), 1).getChannelData(0);
    const lowest = samples.reduce((low, sample) => Math.min(low, sample), 0);
    const highest = samples.reduce((high, sample) => Math.max(high, sample), 0);

    expect(lowest).toBeLessThan(-0.9);
    expect(lowest).toBeGreaterThanOrEqual(-1);
    expect(highest).toBeGreaterThan(0.9);
    expect(highest).toBeLessThanOrEqual(1);
  });
});

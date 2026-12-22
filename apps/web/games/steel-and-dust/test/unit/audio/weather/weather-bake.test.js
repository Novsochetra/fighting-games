import { describe, expect, it } from 'vitest';
import { bake, levelled, seamless } from '../../../../src/audio/live/weather/bake.js';
import { bed, swells } from '../../../../src/audio/live/weather/beds.js';
import { PAINTS } from '../../../../src/audio/live/weather/paints.js';
import { createFakeAudioContext } from '../fake-audio-context.js';

const loudness = (samples) =>
  Math.sqrt(samples.reduce((sum, value) => sum + value * value, 0) / samples.length);

describe('a weather loop', () => {
  it('runs on from its last sample into its first', () => {
    const slope = Float32Array.from({ length: 120 }, (_, i) => i);
    const looped = seamless(slope, 20);

    expect(looped).toHaveLength(100);
    expect(looped[0]).toBe(100);
    expect(looped[99]).toBe(99);
  });

  it('is brought to one loudness, whatever it was painted at', () => {
    const quiet = Float32Array.from({ length: 4000 }, (_, i) => Math.sin(i / 7) * 0.001);

    expect(loudness(levelled(quiet))).toBeCloseTo(0.18, 2);
  });

  it.each(Object.keys(PAINTS))('%s is noise all along, never past full scale', (name) => {
    const context = createFakeAudioContext();
    const buffer = bake(context, name);
    const samples = buffer.getChannelData(0);
    const { seconds, rate, once } = PAINTS[name];
    const quarter = Math.floor(samples.length / 4);
    const parts = [0, 1, 2, 3].map((i) => loudness(samples.slice(i * quarter, (i + 1) * quarter)));

    expect(buffer.duration).toBeCloseTo(seconds, 2);
    expect(buffer.sampleRate).toBe(rate);
    expect(samples.every((value) => Math.abs(value) <= 1)).toBe(true);
    expect(Math.min(...parts.slice(0, once ? 2 : 4))).toBeGreaterThan(0.05);
  });

  it('swells within its depth', () => {
    const swell = swells(0.4, [0.2, 0.3]);
    const levels = Array.from({ length: 300 }, (_, i) => swell(i / 10));

    expect(Math.min(...levels)).toBeGreaterThanOrEqual(0.6 - 1e-9);
    expect(Math.max(...levels)).toBeLessThanOrEqual(1 + 1e-9);
  });

  it('is a band of noise between its two pitches', () => {
    const turnsOf = (low, high) => {
      const track = { samples: new Float32Array(22050), sampleRate: 22050 };
      bed(track, { low, high, level: 1, swell: () => 1 });

      return track.samples.filter((value, i, all) => i > 0 && value * all[i - 1] < 0).length;
    };

    expect(turnsOf(1500, 6000)).toBeGreaterThan(turnsOf(60, 200) * 4);
  });
});

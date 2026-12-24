import { describe, expect, it } from 'vitest';
import { gaugeReading } from '../../../src/hud/lift-gauge.js';

describe('the gauge beside the up and down buttons', () => {
  it('reads the height in the air and the depth in the water', () => {
    const heights = { height: 42, depth: -42 };

    expect(gaugeReading({ situation: 'fly', ...heights })).toEqual({ value: 42, name: 'm up' });
    expect(gaugeReading({ situation: 'swim', height: -9, depth: 9 })).toEqual({
      value: 9,
      name: 'm deep',
    });
  });

  it('never reads below zero', () => {
    expect(gaugeReading({ situation: 'swim', height: 1, depth: -1 }).value).toBe(0);
    expect(gaugeReading({ situation: 'fly', height: -0.2, depth: 0 }).value).toBe(0);
  });
});

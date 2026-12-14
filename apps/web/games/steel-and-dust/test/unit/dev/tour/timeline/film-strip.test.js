import { describe, expect, it } from 'vitest';

import {
  sliceOf,
  STRIP_HEIGHT,
  stripWidth,
} from '../../../../../dev/tour/src/timeline/film-strip.js';

const ROAD = { roadFrom: 0, length: 4000 };

describe('the tour film strip', () => {
  it('keeps the road in proportion at the strip height', () => {
    expect(STRIP_HEIGHT).toBe(64);
    expect(stripWidth({ length: 4000 })).toBe(Math.ceil((4000 * 64) / 176));
  });

  it('lays a slice from the middle of a frame on the open road', () => {
    expect(sliceOf(1000, ROAD)).toEqual({ from: 150, width: 84 });
  });

  it('lays the frame from its left edge where the road starts, and to its right at the end', () => {
    expect(sliceOf(0, ROAD)).toEqual({ from: 0, width: 234 });
    expect(sliceOf(1400, { roadFrom: 1400, length: 4000 })).toEqual({ from: 0, width: 234 });
    expect(sliceOf(3616, ROAD)).toEqual({ from: 150, width: 234 });
  });
});

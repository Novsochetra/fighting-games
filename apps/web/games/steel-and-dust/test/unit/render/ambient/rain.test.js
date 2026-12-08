import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../../src/config.js';
import { ALL_COLORS, rectsOf, ticksUpTo } from './ambient-recorder.js';

const rain = { kind: 'rain', plane: 'front', count: 20, speed: 4, length: 9, drift: 1.1 };

describe('ambient rain', () => {
  const frames = ticksUpTo(600, 10).map((tick) => rectsOf(rain, { tick, cameraX: 80 }));

  it('falls as slanting streaks of 1px-wide steps in the rain color, over the whole screen', () => {
    const rects = frames.flat();

    expect(rects.every((rect) => rect.width === 1 && rect.height === 3)).toBe(true);
    expect(rects.every((rect) => rect.color === ALL_COLORS.rain)).toBe(true);
    expect(Math.min(...rects.map((rect) => rect.y))).toBeLessThan(20);
    expect(Math.max(...rects.map((rect) => rect.y))).toBeGreaterThan(VIEW_HEIGHT - 20);
  });

  it('moves on from one moment to the next', () => {
    expect(frames[1]).not.toEqual(frames[0]);
  });
});

describe("a storm's heavier rain", () => {
  const alphasOf = (effect) =>
    [...new Set(rectsOf(effect, { tick: 120, cameraX: 80 }).map((rect) => rect.alpha))].sort();

  it('draws its near drops at its own `alpha` and its far drops at half of it', () => {
    expect(alphasOf({ ...rain, count: 60, alpha: 0.7 })).toEqual([0.35, 0.7]);
  });

  it("falls back to a shower's 0.5 and 0.25 without one", () => {
    expect(alphasOf({ ...rain, count: 60 })).toEqual([0.25, 0.5]);
  });
});

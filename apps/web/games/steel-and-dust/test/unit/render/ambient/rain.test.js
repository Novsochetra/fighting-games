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

describe('a storm out of the left', () => {
  const streaksOf = (effect, tick) => {
    const rects = rectsOf(effect, { tick, cameraX: 0 });

    return Array.from({ length: effect.count }, (_, i) => rects.slice(i * 3, i * 3 + 3));
  };

  it('slants its rain down to the right, where a plain one falls down to the left', () => {
    const slope = ([top, middle]) => Math.sign(middle.x - top.x);

    expect(streaksOf({ ...rain, lean: 1 }, 90).every((streak) => slope(streak) === 1)).toBe(true);
    expect(streaksOf(rain, 90).every((streak) => slope(streak) === -1)).toBe(true);
  });

  it('carries its drops to the right as they fall', () => {
    const effect = { ...rain, lean: 1 };
    const [before, after] = [90, 92].map((tick) => streaksOf(effect, tick).map(([top]) => top));
    const falling = before.map((top, i) => [top, after[i]]).filter(([top, next]) => next.y > top.y);
    const right = falling.filter(([top, next]) => next.x > top.x);

    expect(falling.length).toBeGreaterThan(10);
    expect(right.length).toBeGreaterThan(falling.length * 0.8);
  });

  it('is the rain it always was without a lean', () => {
    expect(rectsOf({ ...rain, lean: -1 }, { tick: 77, cameraX: 40 })).toEqual(
      rectsOf(rain, { tick: 77, cameraX: 40 }),
    );
  });
});

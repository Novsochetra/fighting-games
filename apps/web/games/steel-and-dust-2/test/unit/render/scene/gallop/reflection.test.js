import { describe, expect, it } from 'vitest';
import { mirrorLine } from '../../../../../src/render/scene/gallop/garland.js';
import {
  isLost,
  shakeOf,
  slideOf,
  stripsOf,
} from '../../../../../src/render/scene/gallop/reflection.js';

const widest = (shake) =>
  Math.max(
    ...Array.from({ length: 60 }, (_, tick) =>
      Math.max(...Array.from({ length: 14 }, (__, i) => Math.abs(slideOf(i, { tick, shake })))),
    ),
  );

describe("Balaha's reflection", () => {
  it('is shaken by a hoof and settles before the next stride is over', () => {
    expect(shakeOf({ struck: 0 })).toBeGreaterThan(3);
    expect(shakeOf({ struck: 7 })).toBeLessThan(shakeOf({ struck: 0 }));
    expect(shakeOf({ struck: 20 })).toBe(1);
    expect(shakeOf({ struck: Infinity })).toBe(1);
    expect(widest(shakeOf({ struck: 0 }))).toBeGreaterThan(widest(1) * 2);
  });

  it('is always broken, by a ripple that goes down it', () => {
    const lostAt = (tick) => Array.from({ length: 14 }, (_, i) => i).filter((i) => isLost(i, tick));

    expect(lostAt(0)).toEqual([3, 7, 11]);
    expect(lostAt(9)).not.toEqual(lostAt(0));
    expect(lostAt(8)).toEqual(lostAt(0));
  });

  it('is cut unevenly, and grows fainter the deeper it lies', () => {
    const strips = stripsOf(40);

    expect(strips.reduce((sum, { high }) => sum + high, 0)).toBe(40);
    expect(new Set(strips.map(({ high }) => high)).size).toBe(3);
    expect(new Set(strips.map(({ aside }) => aside)).size).toBe(strips.length);
    strips.slice(1).forEach(({ clear }, i) => expect(clear).toBeLessThanOrEqual(strips[i].clear));
    expect(strips[strips.length - 1].clear).toBeLessThan(0.35);
  });
});

describe("the rope's reflection", () => {
  const line = mirrorLine({
    ...{ from: { x: 0, y: 182 }, to: { x: 84, y: 160 } },
    ...{ tick: 0, shake: 1 },
  });

  it('lies under the water it hangs over, in no more than three pieces that thin out at their ends', () => {
    const gaps = line.slice(1).filter(({ x }, i) => x - line[i].x > 4);

    expect(line.every(({ y }) => y > 196)).toBe(true);
    expect(gaps.length).toBeLessThan(3);
    expect(line[0].isEnd).toBe(true);
    expect(line[line.length - 1].isEnd).toBe(true);
  });
});

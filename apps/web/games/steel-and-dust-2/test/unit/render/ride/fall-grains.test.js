import { describe, expect, it } from 'vitest';
import { drawFallGrains } from '../../../../src/render/ride/fall-grains.js';

const COLORS = { dust: 'dust', dustShade: 'dustShade' };

function grainsAt(time, colors = COLORS) {
  const rects = [];
  let [color, alpha] = [null, null];
  const painter = {
    use(next) {
      color = next;

      return painter;
    },

    alpha(next) {
      alpha = next;

      return painter;
    },

    rect(x, y, width, height) {
      rects.push({ x, y, width, height, color, alpha });

      return painter;
    },
  };
  drawFallGrains(painter, { left: 100, right: 140, feet: 120, time, colors });

  return rects;
}

describe('the sand that goes up past those who fall', () => {
  it('is single grains, no sticks: two pixels at the most, opaque and in two tones', () => {
    const grains = grainsAt(12);

    expect(Math.max(...grains.map(({ width, height }) => Math.max(width, height)))).toBe(2);
    expect(new Set(grains.map(({ alpha }) => alpha))).toEqual(new Set([1]));
    expect(new Set(grains.map(({ color }) => color))).toEqual(new Set(['dust', 'dustShade']));
  });

  it('hangs in the air grain by grain, none on the next', () => {
    const rows = grainsAt(12).map(({ x, y }) => `${x} ${y}`);

    expect(new Set(rows).size).toBe(rows.length);
  });

  it('is the wall it is rubbed from, where a road names its grain', () => {
    const named = grainsAt(12, { ...COLORS, grain: 'grain', grainShade: 'grainShade' });

    expect(new Set(named.map(({ color }) => color))).toEqual(new Set(['grain', 'grainShade']));
  });

  it('keeps off those who fall, and climbs', () => {
    const [before, after] = [grainsAt(3), grainsAt(4)];

    expect(before.every(({ x, width }) => x + width <= 100 || x >= 140)).toBe(true);
    expect(after[0].y).toBeLessThan(before[0].y);
  });
});

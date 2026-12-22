import { describe, expect, it } from 'vitest';
import { drawSeaSpout, drawSprayCrest, spoutHeight } from '../../../../src/render/fx/sea-spout.js';

describe('a spout of sea water', () => {
  it('bursts up fast, holds, and falls back to nothing', () => {
    const heights = [0, 5, 10, 20, 29, 40].map(spoutHeight);

    expect(heights[1]).toBe(34);
    expect(heights[2]).toBe(34);
    expect(heights[0]).toBeLessThan(heights[1]);
    expect(heights[4]).toBeLessThan(34);
    expect(heights[5]).toBe(0);
  });

  it('draws nothing once it has fallen, and a column that tapers to its crown while up', () => {
    const rects = [];
    const painter = {
      alpha: () => painter,
      use: () => painter,
      rect: (...args) => rects.push(args) && painter,
    };

    drawSeaSpout(painter, { x: 100, y: 184, time: 60 });

    expect(rects).toEqual([]);

    drawSeaSpout(painter, { x: 100, y: 184, time: 8 });

    const rows = rects.filter(([, y, , height]) => height === 1 && y < 182);
    const widthAt = (row) =>
      Math.max(...rows.filter(([, y]) => y === row).map(([, , width]) => width));
    const top = Math.min(...rows.map(([, y]) => y));

    expect(top).toBeGreaterThanOrEqual(146);
    expect(top).toBeLessThanOrEqual(150);
    expect(widthAt(155)).toBeLessThan(widthAt(181));
  });
});

describe("a spout's foot", () => {
  it('is laid column by column with gaps, never as a bar across the deck', () => {
    const rects = [];
    const painter = {
      alpha: () => painter,
      use: () => painter,
      rect: (...args) => rects.push(args) && painter,
    };

    drawSeaSpout(painter, { x: 100, y: 184, time: 16 });

    // beside the column, where only the foot is drawn
    const foot = rects.filter(([x, y]) => y >= 178 && (x < 94 || x > 106));
    const columns = new Set(foot.map(([x]) => x));

    expect(foot.every(([, , width]) => width === 1)).toBe(true);
    expect(columns.size).toBeGreaterThan(3);
    // nine columns stand beside it at this tick, and some are left out
    expect(columns.size).toBeLessThan(9);
  });
});

describe("a sea boss's slam", () => {
  const painter = (rects) => {
    const fake = {
      alpha: () => fake,
      use: () => fake,
      rect: (...args) => rects.push(args) && fake,
    };

    return fake;
  };

  it('runs out as splashes of spray 20 rows or taller while it runs', () => {
    for (const time of [0, 12, 23]) {
      const rects = [];
      drawSprayCrest(painter(rects), { x: 200, y: 180, time, direction: 1 });

      expect(180 - Math.min(...rects.map(([, y]) => y)), `tick ${time}`).toBeGreaterThanOrEqual(20);
    }
  });
});

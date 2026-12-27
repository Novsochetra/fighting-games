import { describe, expect, it } from 'vitest';
import { drawLooseWarning } from '../../../../../src/render/scene/breaking/loose-warning.js';

const FLOOR = 152;
const terrain = { heights: Array.from({ length: 400 }, () => FLOOR), platforms: [] };

function marksOf(block) {
  const marks = [];
  const fills = [];
  const context = {
    globalAlpha: 1,
    fillRect: (...box) => mark(...box),
    rect: (...box) => mark(...box),
    beginPath() {},
    save() {},
    restore() {},
    fill: () => fills.push(marks.length),
  };
  const mark = (x, y, width, height) =>
    marks.push({ x, y, width, height, alpha: context.globalAlpha });
  const plug = { x: 100, ceiling: 74, floor: FLOOR, warn: 60, ...block };
  drawLooseWarning(context, { block: plug, terrain });
  const inks = (rects) => rects.reduce((sum, { width, alpha }) => sum + width * alpha, 0);

  return {
    marks,
    fills,
    grit: marks.filter(({ y }) => y < FLOOR).length,
    shade: marks.filter(({ y }) => y >= FLOOR),
    shadow: inks(marks.filter(({ y }) => y >= FLOOR)),
  };
}

const warningAt = (time) => marksOf({ state: 'warning', time });

describe('the warning of a stone that gives a fair one', () => {
  it('lets grit out from its first ticks, and a shadow that darkens as it goes on', () => {
    const [first, middle, last] = [6, 34, 59].map(warningAt);

    expect(first.grit).toBeGreaterThan(3);
    expect(last.grit).toBeGreaterThan(first.grit);
    expect(first.shadow).toBeGreaterThan(5);
    expect(middle.shadow).toBeGreaterThan(first.shadow);
    expect(last.shadow).toBeGreaterThan(middle.shadow * 1.3);
  });

  it('keeps its shadow on the floor while it falls', () => {
    const falling = marksOf({ state: 'falling', time: 8 });

    expect(falling.grit).toBe(0);
    expect(falling.shadow).toBeGreaterThanOrEqual(warningAt(59).shadow);
  });

  it('fills each of its two shades in one go, or a shaken picture would show seams between rows', () => {
    expect(warningAt(59).fills).toHaveLength(2);
    expect(marksOf({ state: 'falling', time: 8 }).fills).toHaveLength(2);
  });

  it('lets the floor be seen through its shade, in unbroken rows, less of it at the ends', () => {
    for (const { shade } of [6, 34, 59].map(warningAt)) {
      const widest = Math.max(...shade.map(({ width }) => width));

      expect(Math.min(...shade.map(({ width }) => width))).toBeGreaterThan(1);
      expect(Math.max(...shade.map(({ alpha }) => alpha))).toBeLessThanOrEqual(0.5);
      expect(shade.filter(({ width }) => width === widest)).toHaveLength(1);
    }
  });

  it('is drawn in whole pixels', () => {
    for (const mark of warningAt(40).marks) {
      expect([mark.x, mark.y, mark.width, mark.height].every(Number.isInteger)).toBe(true);
    }
  });
});

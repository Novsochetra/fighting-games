import { describe, expect, it } from 'vitest';
import { streakOf } from '../../../src/render/fighters/ap-streak.js';
import { motesOn } from '../../../src/render/fighters/ap-way.js';

// down from where she hangs, then level, over a step in the court
const MARKS = [
  ...[104, 118, 138, 152, 160, 160, 160, 144, 144, 144].map((y, i) => ({ x: 200 + i * 8, y })),
];

describe('the way she will come', () => {
  it('is one thin run of motes, as far apart on the slope as on the level', () => {
    const motes = motesOn(MARKS, 0);
    const gaps = motes.slice(1).map(({ x, y }, i) => Math.hypot(x - motes[i].x, y - motes[i].y));

    expect(Math.min(...gaps)).toBeGreaterThan(2.5);
    expect(Math.max(...gaps)).toBeLessThan(4);
    expect(motes[0].share).toBeLessThan(0.05);
    expect(motes.at(-1).share).toBeGreaterThan(0.95);
  });

  it('runs on toward its end', () => {
    const [one] = motesOn(MARKS, 0);
    const [later] = motesOn(MARKS, 5);

    expect(later.share).toBeGreaterThan(one.share);
  });
});

describe('the streak behind her', () => {
  const at = (own) => streakOf({ x: 200, y: 100, facing: 1, falls: 0, ...own });

  it('lies along her way down, up behind her and never before her face', () => {
    const steep = at({ falls: 1.4 });
    expect(steep).toMatchObject({ name: 'ap-streak-45', alpha: 1, flip: false });
    expect(steep.x).toBeLessThan(150);
    expect(steep.y).toBeLessThan(40);

    const other = at({ falls: 1.4, facing: -1 });
    expect(other.x - 200).toBeCloseTo(200 - steep.x);
    expect(other.flip).toBe(true);
  });

  it('turns level and goes out as she does', () => {
    expect(at({ falls: 0.45 }).name).toBe('ap-streak-25');
    expect(at({ falls: 0.1 }).name).toBe('ap-streak');
    expect(at({ falls: 0.1 }).alpha).toBeLessThan(0.3);
    expect(at({ falls: 0 }).alpha).toBe(0);
    expect(at({ falls: -0.6 }).alpha).toBe(0);
  });

  it('is jade once she is half beaten', () => {
    expect(at({ falls: 1.4, turned: 1 }).name).toBe('ap-streak-45-turned');
    expect(at({ falls: 0.1, turned: 1 }).name).toBe('ap-streak-turned');
  });
});

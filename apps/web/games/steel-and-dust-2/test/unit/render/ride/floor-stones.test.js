import { describe, expect, it } from 'vitest';
import { crumbsOf } from '../../../../src/render/ride/floor-stones.js';

const STONES = Array.from({ length: 14 }, (_, index) => index);
const SIZE = 8;

const crumbsAt = (falling) => STONES.map((index) => crumbsOf(index, { falling, size: SIZE }));

describe('the crumbs behind the stones that fall with the heroes', () => {
  it('are a few at the most, and some stones have none', () => {
    const counts = crumbsAt(20).map((crumbs) => crumbs.length);

    expect(Math.max(...counts)).toBeLessThanOrEqual(3);
    expect(counts.filter((count) => count === 0).length).toBeGreaterThan(1);
    expect(counts.filter((count) => count > 1).length).toBeGreaterThan(3);
  });

  it('are no dotted line: those of one stone are in columns of their own, unevenly far apart', () => {
    for (const crumbs of crumbsAt(20)) {
      expect(new Set(crumbs.map(({ aside }) => aside)).size).toBe(crumbs.length);
    }

    const gaps = crumbsAt(20)
      .filter((crumbs) => crumbs.length === 3)
      .map((crumbs) => crumbs.map(({ over }) => over).sort((one, other) => one - other))
      .map(([first, second, third]) => [second - first, third - second]);
    expect(gaps.length).toBeGreaterThan(0);
    expect(gaps.every(([before, after]) => before !== after)).toBe(true);
  });

  it('come off its own upper side and stay behind it as it falls', () => {
    const crumbs = [0, 7, 20, 45, 90].flatMap(crumbsAt).flat();

    expect(crumbs.every(({ aside }) => Math.abs(aside) <= SIZE)).toBe(true);
    expect(crumbs.every(({ over }) => over >= 1 && over <= 32)).toBe(true);
    expect(crumbsAt(20)).not.toEqual(crumbsAt(24));
    expect(crumbsAt(20)).toEqual(crumbsAt(20));
  });
});

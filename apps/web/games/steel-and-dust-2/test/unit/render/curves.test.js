import { describe, expect, it } from 'vitest';
import { curveThrough, eased, spotsAlong } from '../../../src/render/fx/curves.js';

const CORNER = [
  { x: 0, y: 0 },
  { x: 10, y: 0 },
  { x: 10, y: 10 },
];
const apart = (one, other) => Math.hypot(one.x - other.x, one.y - other.y);

describe('a curve through points', () => {
  it('goes through every one of them and turns a corner in small steps', () => {
    const curve = curveThrough(CORNER, 8);
    expect(curve).toHaveLength(17);
    for (const [at, point] of [
      [0, CORNER[0]],
      [8, CORNER[1]],
      [16, CORNER[2]],
    ]) {
      expect(apart(curve[at], point)).toBeCloseTo(0, 6);
    }

    const turns = curve.slice(1, -1).map((spot, i) => {
      const [before, after] = [curve[i], curve[i + 2]];
      const [came, goes] = [
        Math.atan2(spot.y - before.y, spot.x - before.x),
        Math.atan2(after.y - spot.y, after.x - spot.x),
      ];

      return Math.abs(goes - came);
    });
    expect(Math.max(...turns)).toBeLessThan(0.6);
  });

  it('is the points themselves where there is nothing to bend', () => {
    expect(curveThrough([], 4)).toEqual([]);
    expect(curveThrough([{ x: 3, y: 4 }], 4)).toEqual([{ x: 3, y: 4 }]);
  });
});

describe('eased points', () => {
  it('keep their ends and lose their corners', () => {
    const [start, corner, end] = eased(CORNER, 1);

    expect([start, end]).toEqual([CORNER[0], CORNER[2]]);
    expect(corner).toEqual({ x: 7.5, y: 2.5 });
    expect(eased(CORNER, 0)).toBe(CORNER);
  });
});

describe('spots along a line', () => {
  it('lie as far apart round a corner as on the straight', () => {
    const spots = spotsAlong(CORNER, { gap: 4, from: 1 });

    expect(spots.map(({ x, y }) => [x, y])).toEqual([
      [1, 0],
      [5, 0],
      [9, 0],
      [10, 3],
      [10, 7],
    ]);
    expect(spots[4].share).toBeCloseTo(17 / 20);
  });

  it('are none where there is no way', () => {
    expect(spotsAlong([{ x: 3, y: 4 }], { gap: 4 })).toEqual([]);
  });
});

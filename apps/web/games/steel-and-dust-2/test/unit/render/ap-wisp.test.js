import { describe, expect, it } from 'vitest';
import { tailOf } from '../../../src/render/fx/ap-wisp.js';
import { AP_WISPS } from '../../../src/data/ap.js';
import { wispAt } from '../../../src/sim/bosses/ap-times.js';

const wisp = (time) => ({
  ...{ from: { x: 120, y: 90 }, to: { x: 260, y: 184 } },
  ...{ direction: 1, time },
});
const keyOf = ({ x, y }) => `${x},${y}`;

// three of them left through her nose and her eye
describe('the way of a wisp', () => {
  it('is straight out of her mouth till it is clear of her face, and only then up', () => {
    const { ticks } = AP_WISPS.clears;
    const out = Array.from({ length: ticks + 1 }, (_, time) => wispAt(wisp(time), time));
    expect(out.map(({ y }) => y)).toEqual(out.map(() => 90));
    expect(out[ticks].x - out[0].x).toBeGreaterThan(9);

    const later = wispAt(wisp(0), ticks + 12);
    expect(later.y).toBeLessThan(90);
    expect(later.x).toBeGreaterThan(out[ticks].x);
  });

  it('ends where it was sent', () => {
    const end = wispAt(wisp(0), AP_WISPS.flight);
    expect(end.x).toBeCloseTo(260);
    expect(end.y).toBeCloseTo(184 - 4);
  });
});

describe('what a wisp leaves in the air', () => {
  it('grows out of nothing', () => {
    expect(tailOf(wisp(0))).toEqual([]);
    expect(tailOf(wisp(4)).length).toBeLessThan(tailOf(wisp(20)).length);
  });

  it('leaves her face clear, where three of them set out as one', () => {
    for (const time of [4, 8, 14]) {
      const near = tailOf(wisp(time)).filter(({ x, y }) => Math.hypot(x - 120, y - 90) < 22);
      expect(near).toEqual([]);
    }
  });

  it('is whole pixels of the world, each laid on once', () => {
    const tail = tailOf(wisp(AP_WISPS.flight / 2));
    expect(new Set(tail.map(keyOf)).size).toBe(tail.length);
    expect(tail.every(({ x, y }) => Number.isInteger(x) && Number.isInteger(y))).toBe(true);
  });

  it('stays where it was left', () => {
    const old = new Set(tailOf(wisp(20)).map(keyOf));
    const still = tailOf(wisp(21)).filter((pixel) => old.has(keyOf(pixel)));
    expect(still.length).toBeGreaterThan(8);
  });
});

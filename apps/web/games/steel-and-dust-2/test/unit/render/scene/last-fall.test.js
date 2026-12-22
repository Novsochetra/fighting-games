import { describe, expect, it } from 'vitest';
import { TOPPLE } from '../../../../src/data/topples.js';
import { fallsOf, sinceFall, stirOf } from '../../../../src/render/scene/last-fall.js';

const gameAt = (tickCount, ...landings) => ({
  tickCount,
  topples: landings.map((landedAt) => ({ landedAt })),
});

describe('what came down last', () => {
  it('is long ago while everything stands, or on a road with nothing to fell', () => {
    expect(sinceFall(null)).toBe(Infinity);
    expect(sinceFall({ tickCount: 900 })).toBe(Infinity);
    expect(sinceFall(gameAt(900, null, undefined))).toBe(Infinity);
  });

  it('counts from the latest landing', () => {
    expect(sinceFall(gameAt(900, 200, null, 850))).toBe(50);
  });

  it('stirs the air at once and lets it settle over four seconds', () => {
    expect(stirOf(3, gameAt(500, 500))).toBe(3);
    expect(stirOf(3, gameAt(620, 500))).toBe(2);
    expect(stirOf(3, gameAt(740, 500))).toBe(1);
    expect(stirOf(3, gameAt(5000, 500))).toBe(1);
    expect(stirOf(undefined, gameAt(500, 500))).toBe(1);
  });
});

describe('what is coming down', () => {
  const tower = (state, time, extra) => ({ x: 400, length: 100, state, time, ...extra });

  it('is nothing while it stands or leans', () => {
    expect(fallsOf(null)).toEqual([]);
    expect(fallsOf({ topples: [tower('standing', 90), tower('leaning', 5)] })).toEqual([]);
  });

  it('counts on from the tick it gave way, through the fall and after it', () => {
    const ages = [tower('giving', 5), tower('falling', 3), tower('down', 7)].map(
      (topple) => fallsOf({ topples: [topple] })[0].since,
    );

    expect(ages).toEqual([5, TOPPLE.give + 3, TOPPLE.give + TOPPLE.fall + 7]);
  });

  it('counts from when one with a longer warning of its own gave way', () => {
    const ages = [tower('falling', 3, { give: 36 }), tower('down', 7, { give: 36 })].map(
      (topple) => fallsOf({ topples: [topple] })[0].since,
    );

    expect(ages).toEqual([39, 36 + TOPPLE.fall + 7]);
  });

  it('covers the road it falls on, whichever way it falls', () => {
    const [right, left] = fallsOf({
      topples: [tower('giving', 0, { direction: 1 }), tower('giving', 0, { direction: -1 })],
    });

    expect([right.from, right.to, left.from, left.to]).toEqual([400, 500, 300, 400]);
  });
});

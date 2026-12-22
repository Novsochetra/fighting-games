import { afterEach, describe, expect, it, vi } from 'vitest';
import { floodRowAt, waterRowAt } from '../../../../src/render/scene/ambient/water-row.js';
import { floodLevelAt } from '../../../../src/sim/stage/flood-level.js';

vi.mock('../../../../src/sim/stage/flood-level.js', () => ({ floodLevelAt: vi.fn(() => null) }));

const gameWith = (span) => ({
  terrain: { heights: null, platforms: [], water: span ? [{ from: 0, to: 100, ...span }] : [] },
});

afterEach(() => {
  floodLevelAt.mockImplementation(() => null);
});

describe('the row of the water over a spot', () => {
  it("is a pool's or a lake's own, and none over dry ground or a moat under the screen", () => {
    expect(waterRowAt(gameWith({ level: 196, pool: true }), 50)).toBe(196);
    expect(waterRowAt(gameWith({ level: 196, lake: true }), 50)).toBe(196);
    expect(waterRowAt(gameWith({ level: 224 }), 50)).toBeNull();
    expect(waterRowAt(gameWith({ level: 196, pool: true }), 150)).toBeNull();
    expect(waterRowAt(null, 50)).toBeNull();
  });

  it('is the flood where it stands higher, counted up from the road', () => {
    floodLevelAt.mockImplementation(() => 20.4);

    expect(floodRowAt(gameWith(null), 50)).toBe(164);
    expect(waterRowAt(gameWith(null), 50)).toBe(164);
    expect(waterRowAt(gameWith({ level: 196, pool: true }), 50)).toBe(164);
  });
});

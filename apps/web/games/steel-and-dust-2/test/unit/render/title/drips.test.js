import { describe, expect, it } from 'vitest';
import { TITLE_SCENE_COLORS } from '../../../../src/art/title-scene.js';
import { dripAt, drawDrips } from '../../../../src/render/title/drips.js';
import { drawnRects, record, ticksUpTo } from './title-recorder.js';

const DRIP = { x: 40, y: 90, from: 20 };
const DRIPS = { kind: 'drips', every: 300, drips: [DRIP] };
const TICKS = ticksUpTo(DRIPS.every - 1, 1);
const colors = TITLE_SCENE_COLORS;
const rectsAt = (tick) =>
  drawnRects(record((painter) => drawDrips(painter, { effect: DRIPS, tick, colors })).log);

describe('the drips from the canopy', () => {
  it('fall faster and faster, open a ring on the water, then rest', () => {
    const falls = TICKS.map((tick) => dripAt(DRIPS, 0, tick)?.fall).filter(Number.isFinite);
    const beats = TICKS.map((tick) => dripAt(DRIPS, 0, tick)?.beat).filter(Number.isFinite);
    expect(falls).toEqual([...falls].sort((one, other) => one - other));
    expect(falls[1] - falls[0]).toBeLessThan(falls.at(-1) - falls.at(-2));
    expect([...new Set(beats)]).toEqual([0, 1, 2, 3, 4]);
    expect(dripAt(DRIPS, 0, DRIPS.every - 1)).toBeNull();
  });

  it('never fall all at once', () => {
    expect(dripAt(DRIPS, 0, 0)).toEqual({ fall: 0 });
    expect(dripAt(DRIPS, 1, 0)).not.toEqual({ fall: 0 });
  });

  it('stay between the leaves and the water, and draw nothing while they rest', () => {
    for (const rect of TICKS.flatMap(rectsAt)) {
      expect(rect.y).toBeGreaterThanOrEqual(DRIP.from - 2);
      expect(rect.y + rect.height).toBeLessThanOrEqual(DRIP.y + 2);
      expect(Math.abs(rect.x - DRIP.x)).toBeLessThanOrEqual(9);
    }

    expect(rectsAt(DRIPS.every - 1)).toEqual([]);
  });
});

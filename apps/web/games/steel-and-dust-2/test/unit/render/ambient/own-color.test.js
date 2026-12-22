import { describe, expect, it } from 'vitest';
import { drawnRects, recordEffect } from './ambient-recorder.js';

const COLORS = { leaves: ['#7d8c3e'], fluff: ['#f4efe0'] };
const leaves = { kind: 'leaves', plane: 'front', count: 20, drift: 1, wind: 0.1 };
const bodies = (effect) =>
  new Set(
    drawnRects(recordEffect(effect, { colors: COLORS, tick: 200 }).log)
      .filter((rect) => rect.width * rect.height > 1)
      .map((rect) => rect.color),
  );

describe('an ambient effect with a colour of its own', () => {
  it("is drawn in the road's colour it names instead of its own kind's", () => {
    expect(bodies({ ...leaves, color: 'fluff' })).toEqual(new Set(['#f4efe0']));
    expect(bodies(leaves)).toEqual(new Set(['#7d8c3e']));
  });
});

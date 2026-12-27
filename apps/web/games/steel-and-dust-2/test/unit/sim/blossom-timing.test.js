import { describe, expect, it } from 'vitest';
import { frameCount } from '../../../src/data/hero-sprites.js';
import { SILENT_BLOSSOM } from '../../../src/data/ultimates/silent-blossom.js';
import {
  BLOSSOM_CUTS,
  blossomFrame,
  CUTS_AT,
  FLICK_AT,
  inStillness,
  isGone,
  LAND_ALL_AT,
  PASS_AT,
  SETTLE_AT,
  STILL_AT,
} from '../../../src/sim/ultimates/blossom-timing.js';

const { intro, goneAt, end } = SILENT_BLOSSOM;

describe("the timing of Blossom Ronin's ultimate", () => {
  it('goes from the petals to the cuts, the pass, the crouch, the stillness, the flick and the blow', () => {
    const order = [
      intro,
      goneAt,
      CUTS_AT,
      PASS_AT,
      SETTLE_AT,
      STILL_AT,
      FLICK_AT,
      LAND_ALL_AT,
      end,
    ];
    expect(order).toEqual([...order].sort((early, late) => early - late));
    expect(new Set(order).size).toBe(order.length);
  });

  it('cuts one straight after another from side to side, three times as fast at the end', () => {
    BLOSSOM_CUTS.forEach((cut, index) => {
      expect(BLOSSOM_CUTS[index + 1]?.start ?? PASS_AT).toBe(cut.end);
      expect(BLOSSOM_CUTS[index + 1]?.side).not.toBe(cut.side);
    });
    const ticks = BLOSSOM_CUTS.map((cut) => cut.ticks);
    expect(Math.min(...ticks) * 3).toBeLessThanOrEqual(ticks[0]);
    expect(PASS_AT - CUTS_AT).toBeLessThan(100);
  });

  it('shows a frame its strip has on every tick', () => {
    for (let time = 0; time <= end; time++) {
      const [strip, frame] = blossomFrame(time);
      expect(frame, `${strip} at ${time}`).toBeLessThan(frameCount(strip));
      expect(frame, `${strip} at ${time}`).toBeGreaterThanOrEqual(0);
    }
  });

  it('is nowhere to be seen from the petals to the first cut', () => {
    const times = [goneAt - 1, goneAt, CUTS_AT - 1, CUTS_AT];
    expect(times.map(isGone)).toEqual([false, true, true, false]);
  });

  it('stands under the tree until every cut lands', () => {
    const times = [STILL_AT - 1, STILL_AT, LAND_ALL_AT - 1, LAND_ALL_AT];
    expect(times.map(inStillness)).toEqual([false, true, true, false]);
  });
});

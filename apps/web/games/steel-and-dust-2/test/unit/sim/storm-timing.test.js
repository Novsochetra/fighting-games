import { describe, expect, it } from 'vitest';
import { frameCount } from '../../../src/data/hero-sprites.js';
import { CRIMSON_STORM } from '../../../src/data/ultimates/crimson-storm.js';
import {
  CROSS_AT,
  crossingAt,
  CUT_AT,
  FALL_AT,
  HAUL_AT,
  inReckoning,
  KNEEL_AT,
  STORM_BLOWS,
  stormBlowAt,
  stormFrame,
  whirlFrame,
} from '../../../src/sim/ultimates/storm-timing.js';

const { intro, throwAt, crossings, crossTicks, end } = CRIMSON_STORM;

describe("the timing of Red Storm's ultimate", () => {
  it('goes from the whirl to the throw, the pull, the blows, the crossings, the kneel, the cuts and the fall', () => {
    const order = [intro, throwAt, HAUL_AT, STORM_BLOWS[0].start, CROSS_AT, KNEEL_AT];
    order.push(CUT_AT, FALL_AT, end);
    expect(order).toEqual([...order].sort((early, late) => early - late));
    expect(new Set(order).size).toBe(order.length);
  });

  it('lands each blow inside its own ticks, one straight after another', () => {
    STORM_BLOWS.forEach((blow, index) => {
      expect(blow.strikeAt).toBeGreaterThan(blow.start);
      expect(blow.strikeAt).toBeLessThan(blow.end);
      expect(STORM_BLOWS[index + 1]?.start ?? CROSS_AT).toBe(blow.end);
      expect(stormBlowAt(blow.strikeAt)).toBe(blow);
    });
  });

  it('crosses once for every cut', () => {
    expect(crossingAt(CROSS_AT)).toBe(0);
    expect(crossingAt(KNEEL_AT - 1)).toBe(crossings.length - 1);
    expect(KNEEL_AT - CROSS_AT).toBe(crossings.length * crossTicks);
  });

  it('shows a frame its strip has on every tick', () => {
    for (let time = 0; time <= end; time++) {
      const [strip, frame] = stormFrame(time);
      expect(frame, `${strip} at ${time}`).toBeLessThan(frameCount(strip));
      expect(frame, `${strip} at ${time}`).toBeGreaterThanOrEqual(0);
    }
  });

  it('turns the hook round and round until it is thrown', () => {
    const turns = Array.from({ length: throwAt }, (_, time) => whirlFrame(time));
    expect(new Set(turns)).toEqual(new Set([0, 1, 2, 3, 4]));
    expect(stormFrame(throwAt - 1)[0]).toBe('ult');
    expect(stormFrame(throwAt)[0]).toBe('hook_pull');
  });

  it('is crimson only from the first cut to the fall', () => {
    expect([CUT_AT - 1, CUT_AT, FALL_AT - 1, FALL_AT].map(inReckoning)).toEqual([
      false,
      true,
      true,
      false,
    ]);
  });
});

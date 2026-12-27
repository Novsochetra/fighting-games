import { describe, expect, it } from 'vitest';
import { frameCount } from '../../../src/data/hero-sprites.js';
import { BLUE_CYCLONE } from '../../../src/data/ultimates/blue-cyclone.js';
import {
  AIR_AT,
  AIR_BLOWS,
  BACK_AT,
  BLAST_AT,
  CATCH_AT,
  CYCLONE_AT,
  CYCLONE_BLOWS,
  cycloneFrame,
  DARK_AT,
  DIVE_AT,
  FLY_AT,
  HANG_AT,
  inCyclone,
  LIFT_AT,
  RISE_AT,
  SLAM_AT,
  TURN_AT,
} from '../../../src/sim/ultimates/cyclone-timing.js';

const { intro, throwAt, end } = BLUE_CYCLONE;

describe("the timing of Blue Tiger's ultimate", () => {
  it('goes from the throw and the catch to the blows, the lift, the air, the smash, the dark, the cyclone and the blast', () => {
    const order = [intro, throwAt, FLY_AT, TURN_AT, BACK_AT, CATCH_AT, CYCLONE_BLOWS[0].start];
    order.push(
      RISE_AT,
      LIFT_AT,
      AIR_AT,
      HANG_AT,
      DIVE_AT,
      SLAM_AT,
      DARK_AT,
      CYCLONE_AT,
      BLAST_AT,
      end,
    );
    expect(order).toEqual([...order].sort((early, late) => early - late));
    expect(new Set(order).size).toBe(order.length);
  });

  it.each([
    ['on the road', CYCLONE_BLOWS, RISE_AT],
    ['in the air', AIR_BLOWS, HANG_AT],
  ])(
    'lands each blow %s inside its own ticks, one straight after another',
    (_where, list, last) => {
      list.forEach((blow, index) => {
        expect(blow.strikeAt).toBeGreaterThan(blow.start);
        expect(blow.strikeAt).toBeLessThan(blow.end);
        expect(list[index + 1]?.start ?? last).toBe(blow.end);
      });
    },
  );

  it('shows a frame its strip has on every tick', () => {
    for (let time = 0; time <= end; time++) {
      const [strip, frame] = cycloneFrame(time);
      expect(frame, `${strip} at ${time}`).toBeLessThan(frameCount(strip));
      expect(frame, `${strip} at ${time}`).toBeGreaterThanOrEqual(0);
    }
  });

  it('is dark from the smash until the blast', () => {
    const times = [DARK_AT - 1, DARK_AT, BLAST_AT - 1, BLAST_AT];
    expect(times.map(inCyclone)).toEqual([false, true, true, false]);
  });
});

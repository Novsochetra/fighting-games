import { describe, expect, it } from 'vitest';
import { frameCount } from '../../../src/data/hero-sprites.js';
import { WRATH_OF_THUNDER } from '../../../src/data/ultimates/wrath-of-thunder.js';
import {
  DARK_AT,
  DIVE_AT,
  HANG_AT,
  inThunder,
  LIFT_AT,
  RISE_AT,
  ROLL_AT,
  SLAM_AT,
  SPIN_AT,
  THUNDER_BLOWS,
  thunderBlowAt,
  thunderFrame,
  WRATH_AT,
} from '../../../src/sim/ultimates/thunder-timing.js';

const { intro, dashAt, bolts, darkTicks, end } = WRATH_OF_THUNDER;

describe("the timing of Thunder Master's ultimate", () => {
  it('goes from the blows to the lift, the spin, the rolls, the slam, the dark and the floor', () => {
    const order = [intro, dashAt, THUNDER_BLOWS[0].start, RISE_AT, LIFT_AT, SPIN_AT, ROLL_AT];
    order.push(HANG_AT, DIVE_AT, SLAM_AT, DARK_AT, WRATH_AT, end);
    expect(order).toEqual([...order].sort((early, late) => early - late));
    expect(new Set(order).size).toBe(order.length);
  });

  it('lands each blow inside its own ticks, one straight after another', () => {
    THUNDER_BLOWS.forEach((blow, index) => {
      expect(blow.strikeAt).toBeGreaterThan(blow.start);
      expect(blow.strikeAt).toBeLessThan(blow.end);
      expect(THUNDER_BLOWS[index + 1]?.start ?? RISE_AT).toBe(blow.end);
      expect(thunderBlowAt(blow.strikeAt)).toBe(blow);
    });
  });

  it('shows a frame its strip has on every tick', () => {
    for (let time = 0; time <= end; time++) {
      const [strip, frame] = thunderFrame(time);
      expect(frame, `${strip} at ${time}`).toBeLessThan(frameCount(strip));
      expect(frame, `${strip} at ${time}`).toBeGreaterThanOrEqual(0);
    }
  });

  it('is dark from the slam until lightning runs over the floor, every bolt inside the dark', () => {
    expect([DARK_AT - 1, DARK_AT, WRATH_AT - 1, WRATH_AT].map(inThunder)).toEqual([
      false,
      true,
      true,
      false,
    ]);
    expect(Math.max(...bolts)).toBeLessThan(darkTicks);
  });
});

import { describe, expect, it } from 'vitest';
import { frameCount } from '../../../src/data/hero-sprites.js';
import { NIGHT_OF_BLADES } from '../../../src/data/ultimates/night-of-blades.js';
import {
  AIR_AT,
  AIR_BLOWS,
  bladesFrame,
  BLAST_AT,
  DARK_AT,
  DIVE_AT,
  flashAt,
  HANG_AT,
  inStorm,
  LIFT_AT,
  RISE_AT,
  RUSH_BLOWS,
  SLAM_AT,
  STEP_AT,
  STORM_AT,
} from '../../../src/sim/ultimates/blades-timing.js';

const { intro, rushAt, flashes, end } = NIGHT_OF_BLADES;

describe("the timing of Night Viper's ultimate", () => {
  it('goes from the blows to the lift, the air, the drop, the dark, the storm, the crossed swords and the blast', () => {
    const order = [intro, rushAt, RISE_AT, LIFT_AT, AIR_AT, HANG_AT, DIVE_AT, SLAM_AT, DARK_AT];
    order.push(STORM_AT, STEP_AT, BLAST_AT, end);
    expect(order).toEqual([...order].sort((early, late) => early - late));
    expect(new Set(order).size).toBe(order.length);
  });

  it.each([
    ['on the road', RUSH_BLOWS, RISE_AT],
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
      const [strip, frame] = bladesFrame(time);
      expect(frame, `${strip} at ${time}`).toBeLessThan(frameCount(strip));
      expect(frame, `${strip} at ${time}`).toBeGreaterThanOrEqual(0);
    }
  });

  it('goes through every place she cuts from in the storm', () => {
    expect(flashAt(STORM_AT)).toBe(0);
    expect(flashAt(STEP_AT - 1)).toBe(flashes.length - 1);
  });

  it('is dark from the drop until the blast', () => {
    const times = [DARK_AT - 1, DARK_AT, BLAST_AT - 1, BLAST_AT];
    expect(times.map(inStorm)).toEqual([false, true, true, false]);
  });
});

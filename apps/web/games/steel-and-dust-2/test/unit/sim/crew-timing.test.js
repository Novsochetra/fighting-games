import { describe, expect, it } from 'vitest';
import { frameCount } from '../../../src/data/hero-sprites.js';
import { SHADOW_CREW } from '../../../src/data/ultimates/shadow-crew.js';
import {
  CREW_BLOWS,
  crewBlowAt,
  crewFrame,
  crewLift,
  crewStrikeAt,
  DIVE_AT,
  inBlack,
  KICK_UP_AT,
  LAND_AT,
  SPIN_AT,
  WAVE_AT,
} from '../../../src/sim/ultimates/crew-timing.js';

describe("the timing of Break Spin's ultimate", () => {
  it('runs from the rush to the wave with no gap between the blows', () => {
    expect(CREW_BLOWS[0].start).toBe(SHADOW_CREW.rushAt);
    CREW_BLOWS.slice(1).forEach((blow, i) => expect(blow.start).toBe(CREW_BLOWS[i].end));
    expect(crewBlowAt(SPIN_AT - 1)).toBe(CREW_BLOWS.at(-1));
    expect(crewBlowAt(SPIN_AT)).toBeUndefined();
    const order = [SPIN_AT, crewStrikeAt(0), KICK_UP_AT, DIVE_AT, LAND_AT, WAVE_AT];
    expect(order).toEqual([...order].sort((early, late) => early - late));
  });

  it('lets every shadow strike before he kicks the raiders up', () => {
    expect(crewStrikeAt(SHADOW_CREW.crew.length - 1)).toBeLessThan(KICK_UP_AT);
  });

  it('shows a frame his strips have on every tick', () => {
    for (let time = 0; time <= SHADOW_CREW.end; time++) {
      const [strip, frame] = crewFrame(time);
      expect(frame, `${strip} at ${time}`).toBeGreaterThanOrEqual(0);
      expect(frame, `${strip} at ${time}`).toBeLessThan(frameCount(strip));
    }
  });

  it('carries him up, holds him at the top and brings him down on the landing', () => {
    expect([crewLift(KICK_UP_AT), crewLift(LAND_AT)]).toEqual([0, 0]);
    expect(crewLift(DIVE_AT - 1)).toBe(SHADOW_CREW.riseHeight);
    expect(crewLift(LAND_AT - 1)).toBeLessThan(crewLift(DIVE_AT));
  });

  it('is black from the landing until the wave', () => {
    expect([LAND_AT - 1, LAND_AT, WAVE_AT].map(inBlack)).toEqual([false, true, false]);
  });
});

import { describe, expect, it } from 'vitest';
import { drawSkyLift, liftAt } from '../../../../src/render/scene/sky-lift.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const LIFTS = { period: 660, strength: 0.24 };
const SECOND = 60;
const QUARTER_HOUR = 900 * SECOND;

const beginnings = () =>
  Array.from({ length: QUARTER_HOUR }, (_, tick) => tick).filter(
    (tick) => tick > 0 && liftAt(LIFTS, tick) > 0 && liftAt(LIFTS, tick - 1) === 0,
  );

describe("a far storm's light on the whole sky", () => {
  it('comes every 8 to 14 seconds, never on a beat', () => {
    const starts = beginnings();
    const gaps = starts.slice(1).map((start, i) => (start - starts[i]) / SECOND);

    expect(Math.min(...gaps)).toBeGreaterThanOrEqual(8);
    expect(Math.max(...gaps)).toBeLessThanOrEqual(14);
    expect(new Set(gaps.map(Math.round)).size).toBeGreaterThan(3);
  });

  it('goes up by half a tone, holds the one tone, and comes down by half', () => {
    const [start] = beginnings();
    const tones = Array.from({ length: 14 }, (_, i) => liftAt(LIFTS, start + i) / LIFTS.strength);

    expect(tones).toEqual([0.5, 0.5, 1, 1, 1, 1, 1, 1, 1, 1, 0.5, 0.5, 0.5, 0]);
  });

  it("adds the sky's own picture onto it, and nothing between two lifts or on a sky with none", () => {
    const drawnAt = (tick, lifts) => {
      const { context, log } = createRecordingContext(null);
      const image = { width: 427, height: 216, recordingId: () => 'sky' };
      const plate = { ready: true, parallax: 0.03, lifts, image };
      drawSkyLift(context, plate, { span: { from: 0 }, cameraX: 0, tick, alpha: 1 });

      return log;
    };
    const [start] = beginnings();

    expect(drawnAt(start, LIFTS)).toContain('globalCompositeOperation=lighter');
    expect(drawnAt(start, LIFTS).some((call) => call.startsWith('drawImage(sky'))).toBe(true);
    expect(drawnAt(start - 1, LIFTS)).toEqual([]);
    expect(drawnAt(start, undefined)).toEqual([]);
  });
});

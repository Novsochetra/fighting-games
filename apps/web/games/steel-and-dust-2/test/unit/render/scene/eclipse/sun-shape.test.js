import { describe, expect, it } from 'vitest';
import {
  coronaReach,
  CORONA_FRAMES,
  crownTones,
} from '../../../../../src/render/scene/eclipse/corona-shape.js';
import { toneRuns } from '../../../../../src/render/scene/eclipse/pixel-runs.js';
import { fleckTone, sunTone, TONE } from '../../../../../src/render/scene/eclipse/sun-shape.js';

const radius = 13;
const count = (runs, wanted) =>
  runs.filter(({ tone }) => wanted(tone)).reduce((sum, { width }) => sum + width, 0);
const sunRuns = (phase) => toneRuns(15, (x, y) => sunTone(x, y, { radius, phase }));
const lit = (phase) => count(sunRuns(phase), (tone) => tone !== TONE.moon);

describe('the sun as it is eaten', () => {
  it('is a whole disc at first and at last, and wholly covered in the middle', () => {
    expect(lit(0)).toBe(lit(2));
    expect(count(sunRuns(0), (tone) => tone === TONE.moon)).toBe(0);
    expect(lit(1)).toBe(0);
  });

  it('gives its light up steadily: a half is about a half, a thin thread is still to be seen', () => {
    const shares = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9].map(
      (phase) => lit(phase) / lit(0),
    );

    expect(shares).toEqual([...shares].sort((first, second) => second - first));
    expect(shares[4]).toBeGreaterThan(0.45);
    expect(shares[4]).toBeLessThan(0.7);
    expect(lit(0.9)).toBeGreaterThan(30);
  });

  it('is eaten from the right and comes out on the right', () => {
    const sides = (phase) => sunRuns(phase).filter(({ tone }) => tone !== TONE.moon);

    expect(sides(0.85).every(({ x }) => x < 0)).toBe(true);
    expect(sides(1.15).every(({ x, width }) => x + width > 0)).toBe(true);
  });

  it('throws flecks that are turned half round, as light through a small hole is', () => {
    const fleck = toneRuns(3, (x, y) => fleckTone(x, y, { radius: 3, phase: 0.8 }));

    expect(fleck.length).toBeGreaterThan(3);
    expect(fleck.every(({ x, width }) => x + width > 0)).toBe(true);
  });
});

describe('the pearl crown', () => {
  const runs = (frame) => toneRuns(coronaReach(radius), crownTones({ radius, frame }));

  const toneAt = crownTones({ radius });

  it('leaves the disc itself black and has long rays on one slant and short ones between', () => {
    const reachAt = (angle) => {
      const turn = (angle * Math.PI) / 180;
      const spots = Array.from({ length: 60 }, (_, i) => radius + i);

      return spots.filter((far) => toneAt(Math.cos(turn) * far, Math.sin(turn) * far) !== null)
        .length;
    };

    expect(toneAt(3, -4)).toBeNull();
    expect(reachAt(31)).toBeGreaterThan(30);
    expect(reachAt(211)).toBeGreaterThan(26);
    expect(reachAt(98)).toBeLessThan(16);
    expect(reachAt(98)).toBeGreaterThan(5);
  });

  it('breathes: its frames differ a little and come round to the first', () => {
    const sizes = Array.from({ length: CORONA_FRAMES }, (_, frame) =>
      count(runs(frame), () => true),
    );

    expect(new Set(sizes).size).toBeGreaterThan(2);
    expect(Math.max(...sizes) / Math.min(...sizes)).toBeLessThan(1.2);
    expect(runs(CORONA_FRAMES)).toEqual(runs(0));
  });
});

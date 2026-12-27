import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { wispRuns } from '../../../../src/render/scene/ambient/wind-wisp.js';
import { drawWindWisps } from '../../../../src/render/scene/ambient/wind-wisps.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnRects } from './ambient-recorder.js';

const colors = { windWisps: ['#ffffff', '#cccccc'] };
const WIND = { kind: 'windWisps', count: 12, speed: 3, length: 60, bends: 4, drift: 1 };
const WISP = { x: 10, y: 80, length: 60, bend: 3, phase: 0 };

function drawn(tick = 400) {
  const { context, log } = createRecordingContext(null);
  const effect = { ...WIND, top: 60, bottom: 150 };
  drawWindWisps(createPainter(context), { effect, tick, cameraX: 0, colors });

  return drawnRects(log);
}

// Bug: the wind was ruled level bars with see-through tails, forty of them at once.
describe('a wisp of wind', () => {
  it('comes apart into dots at both its ends', () => {
    const runs = wispRuns(WISP);
    const ends = [runs[0], runs.at(-1)];

    expect(ends.map(({ width }) => width)).toEqual([1, 1]);
    expect(runs[1].x - runs[0].x).toBeGreaterThan(1);
    expect(runs.at(-1).x).toBe(69);
  });

  it('is never level for long, and goes a row at a time', () => {
    const runs = wispRuns(WISP);
    const rows = runs.map(({ y }) => y);

    expect(Math.max(...runs.map(({ width }) => width))).toBeLessThan(22);
    expect(Math.max(...rows) - Math.min(...rows)).toBeGreaterThanOrEqual(3);
    expect(rows.slice(1).every((row, i) => Math.abs(row - rows[i]) <= 1)).toBe(true);
  });

  it('is two rows deep only in its middle, and only where it is near', () => {
    const under = wispRuns({ ...WISP, isDeep: true }).slice(wispRuns(WISP).length);

    expect(under.length).toBeGreaterThan(0);
    expect(under.every(({ x, width }) => x >= 28 && x + width <= 52)).toBe(true);
  });
});

describe('the wind of a road', () => {
  it('has no see-through pixel', () => {
    const rects = drawn();

    expect(rects.length).toBeGreaterThan(10);
    expect(rects.every(({ alpha }) => alpha === 1)).toBe(true);
  });

  it('freshens and lies down again', () => {
    const counts = Array.from({ length: 60 }, (_, i) => drawn(i * 15).length);

    expect(Math.max(...counts)).toBeGreaterThan(Math.min(...counts) * 1.6);
  });
});

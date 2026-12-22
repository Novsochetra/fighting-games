import { describe, expect, it } from 'vitest';
import { TITLE_SCENE_COLORS } from '../../../../src/art/title-scene.js';
import { beamLight, drawBeams } from '../../../../src/render/title/beams.js';
import { drawnRects, record, ticksUpTo } from './title-recorder.js';

const BEAM = { x: 90, y: 6, width: 8, length: 60 };
const BEAMS = { kind: 'beams', slope: 0.8, alpha: 0.2, beams: [BEAM] };
const beamsAt = (tick) =>
  record((painter) => drawBeams(painter, { effect: BEAMS, tick, colors: TITLE_SCENE_COLORS }));
const lights = (log) =>
  log
    .filter((entry) => entry.startsWith('globalAlpha='))
    .map((entry) => Number(entry.slice(12)))
    .filter((alpha) => alpha < 1);

describe('the beams through the canopy', () => {
  it('fall down and to the left, a row at a time, no further than their length', () => {
    for (const tick of ticksUpTo(1200, 97)) {
      const rects = drawnRects(beamsAt(tick).log);
      expect(rects).toHaveLength(BEAM.length);
      expect(rects[0].y).toBe(BEAM.y);
      expect(rects.at(-1).y).toBe(BEAM.y + BEAM.length - 1);
      expect(rects.at(-1).x).toBeLessThan(rects[0].x);
      expect(rects.every(({ width, height }) => width === BEAM.width && height === 1)).toBe(true);
    }
  });

  it('are faint and fade as they fall', () => {
    const seen = lights(beamsAt(300).log);
    expect(Math.max(...seen)).toBeLessThanOrEqual(BEAMS.alpha);
    expect(seen).toEqual([...seen].sort((one, other) => other - one));
    expect(seen.at(-1)).toBeLessThan(seen[0] / 2);
  });

  it('add their light and leave the canvas as they found it', () => {
    const { log, context } = beamsAt(300);
    expect(log).toContain('globalCompositeOperation=lighter');
    expect(context.globalCompositeOperation).toBe('source-over');
    expect(context.globalAlpha).toBe(1);
  });

  it('each brighten and dim on a beat of their own', () => {
    const together = ticksUpTo(1200, 10).filter(
      (tick) => Math.abs(beamLight(0, tick) - beamLight(1, tick)) < 0.1,
    );
    expect(together.length).toBeLessThan(40);
  });
});

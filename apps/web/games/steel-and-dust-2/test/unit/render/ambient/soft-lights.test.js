import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawSoftLights } from '../../../../src/render/scene/ambient/soft-lights.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnRects } from './ambient-recorder.js';

const LAMP = { x: 200, y: 100, rx: 20, ry: 10, ink: 'star', pulse: 200 };
const colors = { softLights: { star: ['far', 'near'] } };

function drawn({ effect = {}, ...options } = {}) {
  const { context, log } = createRecordingContext(null);
  drawSoftLights(createPainter(context), {
    effect: { lights: [LAMP], ...effect },
    colors,
    tick: 0,
    cameraX: 0,
    ...options,
  });

  return { context, log, rects: drawnRects(log) };
}

// how strong the whole light is laid, before its own steps
const strengthOf = (options) =>
  Number(
    drawn(options)
      .log.find((entry) => entry.startsWith('globalAlpha='))
      .split('=')[1],
  );

describe('the soft light round something painted that shines', () => {
  it('lies round its place, inside its reach, its near ink within its far one', () => {
    const { rects } = drawn();
    for (const { x, y, width } of rects) {
      expect(x).toBeGreaterThanOrEqual(LAMP.x - LAMP.rx);
      expect(x + width).toBeLessThanOrEqual(LAMP.x + LAMP.rx + 1);
      expect(Math.abs(y - LAMP.y)).toBeLessThanOrEqual(LAMP.ry);
    }

    const widest = (ink) =>
      Math.max(...rects.filter(({ color }) => color === ink).map(({ width }) => width));
    expect(widest('near')).toBeLessThan(widest('far'));
  });

  it('is added onto the picture, and leaves the painter as it was', () => {
    const { context, log } = drawn();
    const blends = log.filter((entry) => entry.startsWith('globalCompositeOperation='));

    expect(blends).toEqual([
      'globalCompositeOperation=lighter',
      'globalCompositeOperation=source-over',
    ]);
    expect(context.globalAlpha).toBe(1);
  });

  it('breathes slowly, never out', () => {
    const strengths = Array.from({ length: LAMP.pulse }, (_, tick) => strengthOf({ tick }));
    const steps = strengths.slice(1).map((strength, i) => Math.abs(strength - strengths[i]));

    expect(Math.min(...strengths)).toBeGreaterThan(0.3);
    expect(Math.max(...strengths)).toBeLessThanOrEqual(1);
    expect(Math.max(...steps)).toBeLessThan(0.02);
  });

  it('hangs on something in the fight where the scene says so, and goes out with it', () => {
    const effect = { power: (game) => game.light };

    expect(strengthOf({ effect, game: { light: 0.5 } })).toBeCloseTo(strengthOf() / 2);
    expect(drawn({ effect, game: { light: 0 } }).log).toEqual([]);
  });

  it("fades with its zone at the light's own place on the screen", () => {
    const shares = { onSpot: (x) => (x === 150 ? 0.25 : 0) };

    expect(strengthOf({ cameraX: 50, shares })).toBeCloseTo(strengthOf() / 4);
  });

  it('is not drawn off the screen', () => {
    expect(drawn({ cameraX: 221 }).rects).toEqual([]);
    expect(drawn({ cameraX: -204 }).rects).toEqual([]);
    expect(drawn({ cameraX: 220 }).rects.length).toBeGreaterThan(0);
  });
});

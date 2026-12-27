import { describe, expect, it } from 'vitest';
import { LEAF_SHAPES } from '../../../../src/data/leaf-shapes.js';
import { drawAmbientEffect } from '../../../../src/render/scene/ambient/index.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

const colors = { leaves: ['#a8462c'] };
const blown = { kind: 'blownLeaves', count: 1, wind: -0.8, drift: 1 };

function leavesAt(tick, effect = {}) {
  const { painter, rects } = pictureRecorder();
  drawAmbientEffect(painter, { effect: { ...blown, ...effect }, tick, cameraX: 0, colors });

  return rects;
}

const ticks = Array.from({ length: 120 }, (_, i) => i * 3);
const shapeOf = (rects) => {
  const left = Math.min(...rects.map(({ x }) => x));
  const top = Math.min(...rects.map(({ y }) => y));

  return rects.map(({ x, y }) => `${x - left},${y - top}`).join(' ');
};

describe('leaves on the wind', () => {
  it('have a few shapes, each of single pixels, no bigger than a hand', () => {
    expect(LEAF_SHAPES.length).toBeGreaterThanOrEqual(3);
    for (const rows of LEAF_SHAPES.flat()) {
      expect(rows.length).toBeLessThanOrEqual(5);
      expect(new Set(rows.map((row) => row.length)).size).toBe(1);
      expect(rows.join('')).toMatch(/^[.lbd]+$/);
    }
  });

  it('are uneven from their broad sides: a leaf as wide one way as the other flies like a saucer', () => {
    const outlineOf = (rows) => rows.map((row) => row.replace(/[lbd]/g, 'x'));
    const broad = LEAF_SHAPES.flat().filter((rows) => rows.length > 3);

    for (const outline of broad.map(outlineOf)) {
      expect(outline.map((row) => [...row].reverse().join(''))).not.toEqual(outline);
    }
  });

  it('turn over as they go', () => {
    const shapes = new Set(
      ticks
        .map((tick) => leavesAt(tick))
        .filter((rects) => rects.length)
        .map(shapeOf),
    );

    expect(shapes.size).toBeGreaterThanOrEqual(4);
  });

  it('go on a wavy way, not straight down', () => {
    const tops = ticks.map((tick) => leavesAt(tick)[0]?.y).filter((y) => y !== undefined);
    const steps = tops.slice(1).map((y, i) => y - tops[i]);

    expect(steps.some((step) => step < 0 && step > -10)).toBe(true);
    expect(steps.some((step) => step > 0)).toBe(true);
  });

  it('are darker before a wall in the dark', () => {
    const tones = (effect) =>
      new Set(ticks.flatMap((tick) => leavesAt(tick, effect)).map(({ color }) => color));
    const [bright, dark] = [tones({}), tones({ dark: [[-50, 500]] })];

    expect(bright.has('#a8462c')).toBe(true);
    expect(dark.size).toBe(bright.size);
    expect(dark.has('#a8462c')).toBe(false);
  });
});

import { describe, expect, it } from 'vitest';
import { drawSwallows, swallowAt } from '../../../../src/render/scene/ambient/swallows.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const effect = {
  count: 3,
  frames: ['wing-up', 'wing-down'],
  row: 180,
  low: 3,
  high: 50,
  speed: 2.4,
  every: 400,
};
const sprites = picturesOf({ 'wing-up': [14, 9], 'wing-down': [14, 9] });
const passes = Array.from({ length: 1600 }, (_, tick) => swallowAt(effect, 0, tick));
const inAir = passes.filter(Boolean);

function drawn(tick) {
  const recorder = pictureRecorder();
  drawSwallows(recorder.painter, { effect, tick, sprites });

  return recorder.drawn;
}

describe('swallows over the water', () => {
  it('skim it and climb again, never touching it nor going higher than they are let', () => {
    const rows = inAir.map(({ y }) => y);

    expect(Math.max(...rows)).toBeCloseTo(177, 0);
    expect(Math.min(...rows)).toBeCloseTo(130, 0);
  });

  it('cross the screen and are away for a while', () => {
    expect(passes.some((at) => at === null)).toBe(true);
    expect(Math.min(...inAir.map(({ x }) => x))).toBeLessThan(0);
    expect(Math.max(...inAir.map(({ x }) => x))).toBeGreaterThan(384);
  });

  it('beat their wings only as they rise, and are turned the way they fly', () => {
    const shown = passes.flatMap((at, tick) => (at ? [{ at, picture: drawn(tick)[0] }] : []));
    const gliding = shown.filter(({ at }) => !at.isRising);

    expect(new Set(gliding.map(({ picture }) => picture.name))).toEqual(new Set(['wing-up']));
    expect(new Set(shown.map(({ picture }) => picture.name)).size).toBe(2);
    for (const { at, picture } of shown) {
      expect(Boolean(picture.isFlipped)).toBe(at.direction < 0);
    }
  });

  it('are not drawn while their pictures are missing', () => {
    const recorder = pictureRecorder();
    drawSwallows(recorder.painter, { effect, tick: 60, sprites: {} });

    expect(recorder.drawn).toEqual([]);
  });

  it('hunt along a stretch of their zone, so the camera passes them by', () => {
    const along = { ...effect, count: 7, reach: [-80, 1080], parallax: 0.8 };
    const birds = Array.from({ length: 7 }, (_, bird) => bird);
    const xs = (tick, cameraX) => birds.map((bird) => swallowAt(along, bird, tick, cameraX).x);

    expect(xs(50, 100).map((x, bird) => xs(50, 0)[bird] - x)).toEqual(birds.map(() => 80));
    expect(new Set(birds.map((bird) => swallowAt(along, bird, 50).direction))).toEqual(
      new Set([1, -1]),
    );
    for (const cameraX of [0, 200, 400, 600]) {
      const seen = xs(90, cameraX).filter((x) => x > 0 && x < 384);
      expect(seen.length).toBeGreaterThan(0);
      expect(seen.length).toBeLessThan(5);
    }
  });
});
